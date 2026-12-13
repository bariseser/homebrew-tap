"""Create the cask only after verifying a published stable redisos disk image."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

REPO = "bariseser/redisos"
TARGET = Path(__file__).resolve().parents[1] / "Casks/redisos.rb"
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"


def stable(releases):
    versions = [item["tag_name"][1:] for item in releases
                if not item["draft"] and not item["prerelease"]
                and re.fullmatch("v" + VERSION, item["tag_name"])]
    return max(versions, key=parts, default=None)


def parts(version):
    return tuple(map(int, version.split(".")))


def render(version, directory):
    if not re.fullmatch(VERSION, version):
        raise ValueError("Invalid version")
    image = directory / "redisos.dmg"
    checksum = (directory / "redisos.dmg.sha256").read_text().strip()
    digest = sha256(image.read_bytes()).hexdigest()
    if not image.stat().st_size or checksum != digest + "  redisos.dmg":
        raise ValueError("Disk image checksum mismatch")
    return f'''cask "redisos" do
  version "{version}"
  sha256 "{digest}"

  url "https://github.com/{REPO}/releases/download/v#{{version}}/redisos.dmg"
  name "redisos"
  desc "Native Redis client for macOS"
  homepage "https://github.com/{REPO}"

  depends_on arch: :arm64
  depends_on macos: ">= :sonoma"

  app "redisos.app"
end
'''


def main():
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", f"repos/{REPO}/releases?per_page=100"
    ]))
    version = stable(item for page in pages for item in page)
    if not version:
        print("Waiting for the first stable release.")
        return
    if TARGET.exists():
        match = re.search(r'^  version "(' + VERSION + ')"$', TARGET.read_text(), re.M)
        if not match:
            raise ValueError("Unrecognized existing cask")
        if parts(match[1]) >= parts(version):
            print("Cask already current.")
            return
    with TemporaryDirectory() as work:
        subprocess.run(["gh", "release", "download", "v" + version, "--repo", REPO,
                        "--pattern", "redisos.dmg", "--pattern", "redisos.dmg.sha256",
                        "--dir", work], check=True)
        cask = render(version, Path(work))
    TARGET.parent.mkdir(exist_ok=True)
    TARGET.write_text(cask)


if __name__ == "__main__":
    main()
