"""Generate Homebrew casks from verified public releases."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"


def parts(version):
    return tuple(map(int, version.split(".")))


def stable(releases):
    versions = [item["tag_name"][1:] for item in releases
                if not item["draft"] and not item["prerelease"]
                and re.fullmatch("v" + VERSION, item["tag_name"])]
    return max(versions, key=parts, default=None)


def packages():
    entries = json.loads((ROOT / "packages.json").read_text())
    for token, spec in entries.items():
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", token):
            raise ValueError("Invalid cask token")
        for key, pattern in {
            "repository": r"[a-zA-Z0-9-]+/[a-zA-Z0-9][a-zA-Z0-9_.-]*",
            "asset": r"[a-zA-Z0-9][a-zA-Z0-9_.-]*\.dmg",
            "app": r"[a-zA-Z0-9][a-zA-Z0-9_. -]*\.app",
            "arch": r"arm64|intel|universal",
            "macos": r"[a-z][a-z_0-9]*",
            "name": r"[\w .+()-]+",
            "description": r"[\w .,+'()/-]+",
        }.items():
            if not re.fullmatch(pattern, spec[key]):
                raise ValueError(f"Invalid {key} for {token}")
    return entries


def render(token, spec, version, directory):
    if not re.fullmatch(VERSION, version):
        raise ValueError("Invalid version")
    asset = spec["asset"]
    image = directory / asset
    checksum = (directory / (asset + ".sha256")).read_text().strip()
    digest = sha256()
    with image.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    if not image.stat().st_size or checksum != f"{digest.hexdigest()}  {asset}":
        raise ValueError("Disk image checksum mismatch")
    repo = spec["repository"]
    arch = "" if spec["arch"] == "universal" else f'  depends_on arch: :{spec["arch"]}\n'
    return f'''cask "{token}" do
  version "{version}"
  sha256 "{digest.hexdigest()}"

  url "https://github.com/{repo}/releases/download/v#{{version}}/{asset}"
  name "{spec["name"]}"
  desc "{spec["description"]}"
  homepage "https://github.com/{repo}"

{arch}  depends_on macos: ">= :{spec["macos"]}"

  app "{spec["app"]}"
end
'''


def sync(token, spec):
    repo = spec["repository"]
    target = ROOT / "Casks" / (token + ".rb")
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"
    ]))
    version = stable(item for page in pages for item in page)
    if not version:
        print(f"{token}: waiting for the first stable release")
        return
    if target.exists():
        match = re.search(r'^  version "(' + VERSION + ')"$', target.read_text(), re.M)
        if not match:
            raise ValueError("Unrecognized existing cask")
        if parts(match[1]) >= parts(version):
            print(f"{token}: up to date")
            return
    asset = spec["asset"]
    with TemporaryDirectory() as work:
        subprocess.run(["gh", "release", "download", "v" + version, "--repo", repo,
                        "--pattern", asset, "--pattern", asset + ".sha256",
                        "--dir", work], check=True)
        cask = render(token, spec, version, Path(work))
    target.parent.mkdir(exist_ok=True)
    target.write_text(cask)


if __name__ == "__main__":
    for token, spec in packages().items():
        sync(token, spec)
