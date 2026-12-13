from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from sync import render, stable


class ReleaseTests(unittest.TestCase):
    def test_stable(self):
        releases = [dict(tag_name=tag, draft=False, prerelease=False)
                    for tag in ("v1.9.0", "v1.10.0", "v2.0.0-beta.1", "v9.x")]
        releases += [dict(tag_name="v3.0.0", draft=True, prerelease=False),
                     dict(tag_name="v4.0.0", draft=False, prerelease=True)]
        self.assertEqual(stable(releases), "1.10.0")
        self.assertIsNone(stable([]))

    def test_checksum(self):
        with TemporaryDirectory() as work:
            directory = Path(work)
            image = directory / "redisos.dmg"
            image.write_bytes(b"abc")
            (directory / "redisos.dmg.sha256").write_text(
                "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad  redisos.dmg\n")
            self.assertIn('version "0.9.0"', render("0.9.0", directory))
            image.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                render("0.9.0", directory)


if __name__ == "__main__":
    unittest.main()
