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
VERSION = "2.2.1"
PREVIOUS = "f2f94b58e7c5208949090cc925b938ce28875ff5"
BASE = "86b18b5b06d90b224d86033032eaea402d82c6bc"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def entries(text):
    return re.findall(r"^(\d+B?)\. .+$", text, re.M)


def previous(name):
    return subprocess.check_output(["git", "show", PREVIOUS + ":" + str(name)], cwd=ROOT)


def check_cases():
    for stem in ("writing-prompts", "acceptance-cases"):
        page = SKILL / "tests" / (stem + ".md")
        rel = page.relative_to(ROOT)
        legacy = subprocess.check_output(["git", "show", BASE + ":" + str(rel)], cwd=ROOT).decode()
        old = previous(rel).decode()
        check(legacy.replace("v2.1.5", "v2.2.0", 1) == old, "historical cases")
        current = page.read_text(encoding="utf-8")
        order = list(map(str, range(1, 97))) + (["96B"] if stem == "writing-prompts" else [])
        check(entries(old) == order, stem + " previous order")
        check(entries(current) == order + list(map(str, range(97, 104))), stem + " order")
        pattern = r"^\d+B?\. .+$"
        check(re.findall(pattern, old, re.M) == re.findall(pattern, current, re.M)[:len(order)],
              stem + " changes to legacy item")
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
    print("Unchanged legacy items: 96 prompts and criteria, including follow-up 96B.")
    check_evidence()


def headings(path, expected):
    raw = path.read_text(encoding="utf-8")
    ids = re.findall(r"^## ([A-Z]?\d+[B]?) *$", raw, re.M)
    check(ids == expected, (path, ids))
    answers = re.split(r"^## [A-Z]?\d+B? *$", raw, flags=re.M)[1:]
    check(all(a.strip() for a in answers), path)


def check_evidence():
    v = ROOT / "validation/v2.2.0"
    for a, b in ((1,36), (37,72), (73,96)):
        headings(v / "regression" / f"{a:02}-{b}.md", list(map(str,range(a,b+1))))
        review = (v / "regression" / f"read-{a:02}-{b}.md").read_text(encoding="utf-8")
        check(re.findall(r"^\| *(\d+) *\|", review, re.M) == list(map(str,range(a,b+1))), "reading record")
    headings(v / "regression/96B.md", ["96B"])
    for name in ("prompts", "rubric", "arms/baseline", "arms/legacy", "arms/candidate"):
        headings(v / (name+".md"), [f"B{i:02}" for i in range(1,11)])
    for name in ("transfer", "transfer-first", "transfer-final"):
        headings(v / (name+".md"), [f"T{i:02}" for i in range(1,7)])
    for line in (v / "protocol.sha256").read_text(encoding="utf-8").splitlines()[:2]:
        checksum, name = line.split("  ", 1)
        check(digest((v / name).read_bytes()) == checksum, name)
    for line in (v / "protocol.sha256").read_text(encoding="utf-8").splitlines()[2:]:
        checksum, name = line.split("  ", 1)
        old = v / "first" / (Path(name).name + ".txt")
        check(digest(old.read_bytes() if old.exists() else previous(name)) == checksum, name)
    for prefix, record in (("regression", "regression/initial.sha256"), ("", "extended/protocol.sha256")):
        for line in (v / record).read_text(encoding="utf-8").splitlines():
            checksum, name = line.split("  ", 1)
            check(digest((v / prefix / name).read_bytes()) == checksum, name)
    headings(v / "regression/rerun.md", "2 26 27 80 83 89 94".split())
    import transfer
    for name, text in transfer.materials().items():
        check((v / "extended" / name).read_bytes() == text.encode(), name)
    for suffix in ("", "-2"):
        review = (v / "extended" / ("review"+suffix+".md")).read_text(encoding="utf-8")
        labels = re.findall(r"^## T\d+ / (D\d+)$", transfer.materials()["texts.md"], re.M)
        check(re.findall(r"^\| *(D\d+) *\|", review, re.M) == labels and len(labels) == 24, "transfer review")
    for line in (v / "second.sha256").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        old = v / "second" / (Path(name).name + ".txt")
        check(digest(old.read_bytes() if old.exists() else previous(name)) == checksum, name)
    check(digest((v / "holdout.md").read_bytes()) == (v / "holdout.sha256").read_text().split()[0], "further tasks")
    for name in ("holdout", "holdout-answers"):
        headings(v / (name+".md"), [f"N{i:02}" for i in range(1,5)])
    headings(v / "transfer-release.md", transfer.CASES)
    headings(v / "regression/final-check.md", ["2","26","27"])
    import blind
    work = v / "masked"
    import json
    for name, data in blind.materials(v / "arms", 220).items():
        check((work / name).read_bytes() == data, name)
    key = (work / "key.json").read_bytes()
    table = json.loads(key)
    for suffix in ("", "-2"):
        reviews = (work / ("filled"+suffix+".csv")).read_bytes()
        scores = blind.read_scores(reviews, {row['id'] for row in table['rows']})
        text = blind.report(table, scores, digest(key), digest(reviews), True)
        check(text == (v / ("report"+suffix+".md")).read_text(encoding="utf-8"), "score replay")
    print("v2.2.0 records verified, historical blinded allocations and scores replayed.")


def check_current():
    folder = ROOT / "validation/v2.2.1"
    expected = {SKILL / "SKILL.md", SKILL / "agents/openai.yaml",
                *(SKILL / "references").glob("*.md"), *(SKILL / "tests").glob("*.md")}
    for line in (folder / "protocol.sha256").read_text().splitlines():
        checksum, name = line.split("  ", 1)
        path = ROOT / name
        expected.remove(path)
        snapshot = folder / "first" / (path.name + ".txt")
        check(digest((snapshot if snapshot.is_file() else path).read_bytes()) == checksum, name)
    check(not expected, expected)
    reg = folder / "regression"
    for a, b in ((1,36), (37,72), (73,96), (97,103)):
        filename = f"{a:02}-{b}.md"
        ids = list(map(str, range(a,b+1)))
        headings(reg / filename, ids)
        table = (reg / ("read-"+filename)).read_text(encoding="utf-8")
        rows = re.findall(r"^\| *(\d+) *\| *(通过|复测) *\| *([^|\n]+)\|$", table, re.M)
        check([row[0] for row in rows] == ids, filename + " reviews")
        check(all(row[2].strip() for row in rows), filename + " missing review")
        print(filename, "first-pass decisions:", sum(row[1]=="通过" for row in rows), "/", len(rows))
    headings(reg / "96B.md", ["96B"])
    checksum, name = (reg / "initial.sha256").read_text().strip().split("  ", 1)
    check(name == "73-96.md" and digest((reg / name).read_bytes()) == checksum, "pre-96B")
    for record in ("recheck.sha256", "blind.sha256"):
        for line in (folder / record).read_text().splitlines():
            checksum, name = line.split("  ", 1)
            check(digest((ROOT / name).read_bytes()) == checksum, name)
    headings(folder / "new-prompts.md", ["E1", "E2", "E3"])
    headings(reg / "rerun.md", "14 26 27 45 90 102 E1 E2 E3".split())
    headings(reg / "final-seven.md", list(map(str,range(97,104))))
    import mask_results
    for name, text in mask_results.materials().items():
        check((folder / name).read_bytes() == text.encode(), name)
    check((folder / "report.md").read_bytes() == mask_results.report().encode(),
          "v2.2.1 blind review summary")
    print("v2.2.1 writing files and review records checked. Scores are read from reviews.")


def content():
    files = {}
    for path in sorted(SKILL.rglob("*")):
        check(not path.is_symlink(), path)
        if not path.is_file() or path.name == "SHA256SUMS.txt":
            continue
        check(path.name == "LICENSE" or path.suffix in (".md", ".yaml") or path == SKILL / "scripts/read_sections.py", path)
        check(not any(part.startswith(".") for part in path.relative_to(SKILL).parts), path)
        files[path.relative_to(SKILL).as_posix()] = path.read_bytes()
    check(len(files) == 22, "payload count")
    for name in ("ATTRIBUTION.md", "LICENSE"):
        check(files[name] == (ROOT / name).read_bytes(), name)
    for rel, data in files.items():
        if rel.startswith(("references/", "tests/")):
            check(("v"+VERSION).encode() in data[:240], rel)
    for name in ("SKILL.md", "agents/openai.yaml", "README.md", "ATTRIBUTION.md", "CHANGELOG.md"):
        check(VERSION.encode() in files[name][:500], name)
    for name in ("SKILL.md", "references/style-charter.md", "references/scientific-judgment.md"):
        check(len(files[name]) <= 6500, name)
    for name in ("methods-reporting", "results-reporting"):
        rel = "references/" + name + ".md"
        base = subprocess.check_output(["git", "show", BASE + ":" + (SKILL/rel).relative_to(ROOT).as_posix()], cwd=ROOT)
        old = base.decode().replace("v2.1.5", "v2.2.0", 1).splitlines()
        historic = previous((SKILL / rel).relative_to(ROOT)).decode()
        live = iter(historic.splitlines())
        check(all(line in live for line in old), "historical specialty: " + name)
        current = files[rel].decode()
        if name == "methods-reporting":
            check(historic.replace("v2.2.0", "v"+VERSION, 1) == current, name)
        else:
            for heading in ("多个比较怎样读得清", "给首句减负", "从统计结果回到所测对象",
                            "不同证据能说多远", "多阶段研究怎样承接"):
                part = historic.split("## "+heading+"\n", 1)[1].split("\n## ", 1)[0]
                check("## "+heading+"\n"+part in current, heading)
            rows = iter(current.splitlines())
            check(all(row in rows for row in historic.splitlines()
                      if row.startswith("|") and not row.startswith("| 实际执行偏离")), name)
    old_charter = subprocess.check_output(["git", "show", BASE + ":skills/" + NAME + "/references/style-charter.md"], cwd=ROOT).decode()
    old_details = old_charter.split("### 2.2 ", 1)[1].split("## 三、", 1)[0]
    pages = ["references/"+n+".md" for n in ("composition","observations")]
    historic = "\n".join(previous((SKILL / n).relative_to(ROOT)).decode() for n in pages)
    for line in old_details.splitlines()[1:]:
        if line and not line.startswith("#"):
            check(line.replace("**v2.0 增补：**", "") in historic, "missing historical content")
    for name in pages:
        old = previous((SKILL / name).relative_to(ROOT)).decode()
        new = files[name].decode()
        parts = r"^### 2\.(\d+) "
        check(re.findall(parts, old, re.M) == re.findall(parts, new, re.M), name)
        before, after = [re.split(parts, data, flags=re.M) for data in (old, new)]
        for number, a, b in zip(before[1::2], before[2::2], after[2::2]):
            if int(number) not in {8, 19, 20, 24, 29}:
                check(a == b, "unrelated change to clause 2." + number)
    material = "\n".join(files[n].decode() for n in pages)
    check(re.findall(r"^### 2\.(\d+) ", material, re.M) == list(map(str,range(2,33))), "clauses")
    index = "".join(f"{digest(data)}  {name}\n" for name, data in files.items())
    files["SHA256SUMS.txt"] = index.encode()
    return files


def check_references(files):
    paths = [SKILL / name for name in files]
    paths += list(ROOT.glob("*.md")) + list((ROOT / "validation").rglob("*.md"))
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
            if url.endswith("#结果六问"):
                check("\n## 结果六问\n" in target.read_text(), url)
            links += 1
    print(f"Resolved relative Markdown links: {links}")


def archive(directory, files):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{NAME}-public-v{VERSION}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as z:
        for rel, data in sorted(files.items()):
            info = zipfile.ZipInfo(NAME + "/" + rel, (2026, 12, 26, 0, 0, 0))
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
    check_current()
    bundle = content()
    check_references(bundle)
    check((SKILL / "SHA256SUMS.txt").read_bytes() == bundle["SHA256SUMS.txt"], "inner SHA256SUMS")
    if args.build:
        archive(args.build, bundle)
