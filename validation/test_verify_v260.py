"""Synthetic records exercise the v2.6.0 verifier without reading the trial."""
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import check_release as release
import verify_v260 as v


def write(path, text):
    path.write_text(text, encoding="utf-8")


def manifest(path, base, files):
    write(path, "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(base).as_posix()}\n"
                        for p in files))


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.data = self.root / "validation/v2.6.0"
        self.held = self.data / "held"
        self.reg = self.data / "regression"
        self.skill = self.root / "skills/academic-narrative-writing"
        for path in (self.held, self.reg, self.skill):
            path.mkdir(parents=True)

    def trial(self):
        data = {name: {q: f"{name} {q}" for q in v.IDS} for name in ("tasks", "reader", *v.ARMS)}
        data["key"] = v.assign()
        data["anonymous"] = {q: {code: data[arm][q] for code, arm in row.items()}
                             for q, row in data["key"].items()}
        data["reverse"] = {q: dict(reversed(list(data["anonymous"][q].items())))
                           for q in reversed(v.IDS)}
        for report in ("read", "read2"):
            data[report] = {q: {"pick": list("ABC"[:i % 4]), "note": "text"}
                            for i, q in enumerate(v.IDS)}
        for name, contents in data.items():
            write(self.held / f"{name}.json", json.dumps(contents))
        manifest(self.held / "sealed.sha256", self.held,
                 [self.held / "tasks.json", self.held / "reader.json"])
        return data

    def regression(self):
        for a, b in v.GROUPS:
            write(self.reg / f"{a:02}-{b}.md", "".join(f"## {i}\ntext\n" for i in range(a, b+1)))
        manifest(self.reg / "initial.sha256", self.reg, [self.reg / "73-96.md"])
        write(self.reg / "96B.md", "## 96B\nfollow-up\n")
        table = ["id\tdecision\treason"]
        for i in range(1, 172):
            decision = "revise" if i in (1, 171) else "pass"
            table.append(f"{i}\t{decision}\ttext")
        write(self.reg / "decisions.tsv", "\n".join(table))
        write(self.reg / "edits.md", "## 1\nfirst\n## 171\nlast\n")

    def test_assignment_balance_and_order(self):
        key = v.assign()
        self.assertEqual(v.SEED, 260102)
        self.assertEqual(key, v.assign())
        self.assertEqual(list(key), [f"Q{i:02}" for i in range(1, 11)])
        self.assertEqual(len({tuple(row.values()) for row in key.values()}), 6)
        for row in key.values():
            self.assertEqual(list(row), list("ABC"))
            self.assertEqual(set(row.values()), {"base", "free", "final"})
        for letter in "ABC":
            self.assertEqual(sorted(Counter(row[letter] for row in key.values()).values()), [3, 3, 4])

    def test_complete_records_and_manifests(self):
        self.trial()
        self.regression()
        protocol = self.data / "protocol.md"
        payload = self.skill / "SHA256SUMS.txt"
        write(protocol, "protocol")
        write(payload, "release manifest")
        manifest(self.data / "frozen.sha256", self.root,
                 [protocol, self.held / "sealed.sha256", payload])
        manifest(self.data / "reviewed.sha256", self.data,
                 [p for p in self.data.rglob("*") if p.is_file()])
        with redirect_stdout(StringIO()) as report:
            v.check_current(self.root)
        self.assertIn("1-171: 169 pass, 2 revise", report.getvalue())
        self.assertIn("Q01 read []", report.getvalue())
        self.assertIn("Q04 read2 " + str(list(v.assign()["Q04"].values())), report.getvalue())
        write(payload, "different package")
        with self.assertRaisesRegex(ValueError, "frozen.sha256"):
            v.check_current(self.root)
        write(self.data / "new.md", "unlisted")
        with self.assertRaisesRegex(ValueError, "reviewed.sha256"):
            v.check_current(self.root)

    def test_masking_and_review_errors(self):
        data = self.trial()
        for name, replacement in [
            ("anonymous", {"Q01": data["anonymous"]["Q02"]}),
            ("reverse", {"Q01": data["anonymous"]["Q01"]}),
            ("key", {"Q01": dict.fromkeys("ABC", "base")}),
            ("free", {"Q01": "  "}),
            ("read", {"Q01": {"pick": ["A", "A"], "note": "reason"}}),
            ("read2", {"Q01": {"pick": ["D"], "note": "reason"}}),
            ("read2", {"Q01": {"pick": [], "note": " "}}),
        ]:
            with self.subTest(name=name, replacement=replacement), redirect_stdout(StringIO()):
                path = self.held / f"{name}.json"
                write(path, json.dumps({**data[name], **replacement}))
                with self.assertRaises(ValueError):
                    v.check_held(self.held)
                write(path, json.dumps(data[name]))
        write(self.held / "reverse.json", json.dumps(data["reverse"], sort_keys=True))
        with self.assertRaisesRegex(ValueError, "question order"):
            v.check_held(self.held)

    def test_missing_or_corrupt_regression_records(self):
        self.regression()
        for name, text in [("96B.md", "## 96B\n"), ("144-171.md", "## 144\ntext"),
                           ("edits.md", "## 1\ntext\n"), ("decisions.tsv", "id\tdecision\treason"),
                           ("initial.sha256", "")]:
            with self.subTest(name=name):
                path = self.reg / name
                original = path.read_text(encoding="utf-8")
                write(path, text)
                with self.assertRaises(ValueError):
                    v.check_regression(self.reg)
                write(path, original)

    def test_fragment_and_archive(self):
        page = self.skill / "SKILL.md"
        write(page, "## Heading\n[section](#Heading)\n")
        files = {page.name: page.read_bytes()}
        with patch.multiple(release, ROOT=self.root, SKILL=self.skill), redirect_stdout(StringIO()):
            release.check_references(files)
            write(page, "[section](#Missing)\n")
            with self.assertRaisesRegex(ValueError, "Missing"):
                release.check_references(files)
            for directory in ("first", "second"):
                release.archive(self.root / directory, files)
        for file in ("academic-narrative-writing-public-v2.6.0.zip", "SHA256SUMS.txt"):
            self.assertEqual((self.root / "first" / file).read_bytes(),
                             (self.root / "second" / file).read_bytes())


if __name__ == "__main__":
    unittest.main()
