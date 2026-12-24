"""Verify structure and optionally rebuild the ZIP. Writing is evaluated separately."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "academic-narrative-writing"
SKILL = ROOT / "skills" / NAME
VERSION = "2.1.5"
BASE = "9bcef39ba445028554e2fe5347b19a1ee9c1377d"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def entries(text):
    return re.findall(r"^(\d+B?)\. .+$", text, re.M)


def check_cases():
    for stem in ("writing-prompts", "acceptance-cases"):
        page = SKILL / "tests" / (stem + ".md")
        previous = subprocess.check_output(
            ["git", "show", BASE + ":" + page.relative_to(ROOT).as_posix()],
            cwd=ROOT,
        ).decode()
        current = page.read_text(encoding="utf-8")
        old = re.findall(r"^\d+\. .+$", previous, re.M)
        new = re.findall(r"^\d+\. .+$", current, re.M)
        check(len(old) == 72 and old == new[:72], stem + " legacy cases")
        extra = ["96B"] if stem == "writing-prompts" else []
        check(entries(current) == [str(i) for i in range(1, 97)] + extra, stem)
    for first, last in ((1, 36), (37, 72), (73, 96)):
        data = (ROOT / "validation" / f"answers-{first:02d}-{last}.md").read_bytes()
        ids = re.findall(r"^## (\d+B?) *$", data.decode(), re.M)
        check(ids == [str(i) for i in range(first, last+1)] + (["96B"] if last == 96 else []), ids)
        if last == 96:
            check(digest(data[:13741]) == "f975868b3bd3a3a8539c6b4e7a02ace8780c21293398348ea88f48850af63f75", "initial draft")
    reruns = {
        "retest.md": "12 23 24 26 47 53 74 80 90 94 T1 T2 T3",
        "second-retest.md": "26 27 47 76 89 90",
        "title-trial.md": "26 H1 H2 H3 H4",
    }
    for filename, order in reruns.items():
        body = (ROOT / "validation" / filename).read_text(encoding="utf-8")
        check(re.findall(r"^## ([TH]?\d+) *$", body, re.M) == order.split(), filename)
    record = (ROOT / "validation" / "review.md").read_text(encoding="utf-8")
    check(re.findall(r"^\| (\d+) \|", record, re.M) == [str(i) for i in range(1, 97)], "review")
    print("Unchanged legacy items: 72 prompts and 72 criteria. Case records: 96 plus 96B.")


def content():
    files = {}
    for path in sorted(SKILL.rglob("*")):
        check(not path.is_symlink(), path)
        if not path.is_file() or path.name == "SHA256SUMS.txt":
            continue
        check(path.name == "LICENSE" or path.suffix in (".md", ".yaml"), path)
        check(not any(part.startswith(".") for part in path.relative_to(SKILL).parts), path)
        files[path.relative_to(SKILL).as_posix()] = path.read_bytes()
    check(len(files) == 18, "payload count")
    for name in ("ATTRIBUTION.md", "LICENSE"):
        check(files[name] == (ROOT / name).read_bytes(), name)
    for rel, data in files.items():
        if rel.startswith(("references/", "tests/")):
            check(("v"+VERSION).encode() in data[:240], rel)
    index = "".join(f"{digest(data)}  {name}\n" for name, data in files.items())
    files["SHA256SUMS.txt"] = index.encode()
    return files


def check_references(files):
    paths = [SKILL / name for name in files]
    paths += list(ROOT.glob("*.md")) + list((ROOT / "validation").glob("*.md"))
    links = 0
    for path in paths:
        if path.suffix != ".md":
            continue
        for url in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if url.startswith(("https://", "http://", "#")):
                continue
            target = (path.parent / url.split("#")[0]).resolve()
            scope = SKILL if SKILL in path.parents else ROOT
            check(target.is_file() and scope in target.parents, f"{path.name} -> {url}")
            links += 1
    print(f"Resolved relative Markdown links: {links}")


def archive(directory, files):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{NAME}-public-v{VERSION}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as z:
        for rel, data in sorted(files.items()):
            info = zipfile.ZipInfo(NAME + "/" + rel, (2026, 12, 24, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with zipfile.ZipFile(target) as z:
        check(z.testzip() is None and len(z.namelist()) == len(files), "ZIP")
        for name, data in files.items():
            check(z.read(NAME + "/" + name) == data, name)
    line = digest(target.read_bytes()) + "  " + target.name
    (directory / "SHA256SUMS.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", type=Path)
    args = parser.parse_args()
    check_cases()
    bundle = content()
    check_references(bundle)
    check((SKILL / "SHA256SUMS.txt").read_bytes() == bundle["SHA256SUMS.txt"], "inner SHA256SUMS")
    if args.build:
        archive(args.build, bundle)
