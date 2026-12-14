from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from sync import packages, render, stable


class ReleaseTests(unittest.TestCase):
    def test_stable(self):
        releases = [dict(tag_name=tag, draft=False, prerelease=False)
                    for tag in ("v1.9.0", "v1.10.0", "v2.0.0-beta.1", "v9.x")]
        releases += [dict(tag_name="v3.0.0", draft=True, prerelease=False),
                     dict(tag_name="v4.0.0", draft=False, prerelease=True)]
        self.assertEqual(stable(releases), "1.10.0")
        self.assertIsNone(stable([]))

    def test_manifest(self):
        self.assertTrue(packages())

    def test_checksum(self):
        spec = dict(repository="example/demo", asset="demo.dmg", app="Demo.app",
                    name="Demo", description="A test app", arch="arm64", macos="sonoma")
        with TemporaryDirectory() as work:
            directory = Path(work)
            image = directory / "demo.dmg"
            image.write_bytes(b"abc")
            (directory / "demo.dmg.sha256").write_text(
                "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad  demo.dmg\n")
            self.assertIn('version "0.9.0"', render("demo", spec, "0.9.0", directory))
            result = render("demo", spec, "0.9.0", directory)
            self.assertIn("example/demo/releases/download/v#{version}/demo.dmg", result)
            self.assertIn('app "Demo.app"', result)
            self.assertIn("depends_on arch: :arm64", result)
            self.assertIn("  depends_on macos: :sonoma", result.splitlines())
            spec["arch"] = "universal"
            self.assertNotIn("depends_on arch", render("demo", spec, "0.9.0", directory))
            image.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                render("demo", spec, "0.9.0", directory)


if __name__ == "__main__":
    unittest.main()
