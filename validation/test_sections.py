"""Check the optional reader from outside the installed skill directory."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch


SKILL = Path(__file__).resolve().parents[1] / "skills" / "academic-narrative-writing"
SCRIPT = SKILL / "scripts" / "read_sections.py"
sys.path.insert(0, str(SCRIPT.parent))
import read_sections as reader


def cli(*args):
    return subprocess.run(
        [sys.executable, "-B", str(SCRIPT), *args],
        cwd=SKILL.parents[1], capture_output=True,
    )


class ReaderTests(unittest.TestCase):
    def test_every_reference(self):
        paths = sorted((SKILL / "references").glob("*.md"))
        self.assertTrue(paths)
        listing = cli("--list")
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertEqual(listing.stdout.decode().splitlines(), [p.stem for p in paths])
        for path in paths:
            with self.subTest(name=path.stem):
                data = path.read_bytes()
                lines = data.splitlines(keepends=True)
                pages = reader.paginate(data)
                self.assertEqual(b"".join(p.body for p in pages), data)
                start = 1
                for i, (first, last, body) in enumerate(pages, 1):
                    self.assertEqual(first, start)
                    self.assertGreaterEqual(last, first)
                    self.assertEqual(body, b"".join(lines[first - 1:last]))
                    self.assertTrue(0 < len(body) <= 6500)
                    body.decode("utf-8")
                    start = last + 1
                    result = cli(path.stem, str(i))
                    self.assertEqual(result.returncode, 0, result.stderr)
                    header = f"[{path.stem} | page {i}/{len(pages)} | lines {first}-{last}]"
                    marker = f"NEXT {path.stem} {i+1}" if i < len(pages) else f"END {path.stem}"
                    payload = body if body.endswith(b"\n") else body + b"\n"
                    self.assertEqual(result.stdout, header.encode() + b"\n" + payload
                                     + f"[{marker}]\n".encode())
                self.assertEqual(start, len(lines) + 1)

    def test_defaults_and_errors(self):
        self.assertEqual(cli("style-charter").stdout, reader.read_page("style-charter", 1))
        for args in ((), ("--list", "style-charter"), ("../SKILL",), ("style-charter.md",),
                     ("..\\README",), (str(SKILL / "README.md"),), ("missing",),
                     ("style-charter", "0"), ("style-charter", "-1"),
                     ("style-charter", "9999"), ("style-charter", "2.5")):
            with self.subTest(args=args):
                result = cli(*args)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"error:", result.stderr)

    def test_symlinks_rejected_before_reading(self):
        root = reader.REFERENCES
        for link in (root, root / "style-charter.md"):
            with self.subTest(link=link), patch.object(Path, "is_symlink", lambda p: p == link):
                with patch.object(Path, "read_bytes") as read:
                    with self.assertRaises(ValueError):
                        reader.read_page("style-charter")
                    read.assert_not_called()

    def test_exact_byte_boundary_and_missing_final_newline(self):
        full = ("文" * 2166 + "\r\n").encode()
        tail = "\n末行".encode()
        self.assertEqual(len(full), 6500)
        self.assertEqual(reader.paginate(full + tail), [
            reader.Page(1, 1, full), reader.Page(2, 3, tail),
        ])

    def test_reject_incomplete_output(self):
        with self.assertRaisesRegex(ValueError, "line 2 exceeds 6500 bytes"):
            reader.paginate(b"a\n" + "字".encode() * 2167)
        with self.assertRaises(UnicodeDecodeError):
            reader.paginate(b"\xff")
        with self.assertRaises(ValueError):
            reader.paginate(b"")


if __name__ == "__main__":
    unittest.main()
