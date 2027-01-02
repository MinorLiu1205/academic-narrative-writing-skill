"""Verify structure and optionally rebuild the ZIP. Writing is evaluated separately."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "academic-narrative-writing"
SKILL = ROOT / "skills" / NAME
VERSION = "2.6.0"
V250 = "ef955fa69ab92dd85d4360b7900635ef8a1aa5fb"
V241 = "e0de440ce8bfa9cdfebdeef0cd3274e189b8780c"
V240 = "dee339acf4682430517bfe7b54fb67865641f215"
V230 = "963b61345407cab7eb03c74e02a035a0d492fc9a"
V221 = "86c5219da69adfaf0e419d983e0798accbc34c7a"
V220 = "f2f94b58e7c5208949090cc925b938ce28875ff5"
V215 = "86b18b5b06d90b224d86033032eaea402d82c6bc"
GROUPS = ((1, 36), (37, 72), (73, 103), (104, 115))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def at_commit(revision, name):
    return subprocess.check_output(["git", "show", f"{revision}:{Path(name).as_posix()}"], cwd=ROOT)


def check_historical_manifests():
    """Verify the old checksum lists before using their file names and digests."""
    for version in ("v2.2.0", "v2.2.1"):
        folder = ROOT / "validation" / version
        for path in folder.rglob("*.sha256"):
            rel = path.relative_to(ROOT)
            check(path.read_bytes() == at_commit(V221, rel), f"changed record: {rel}")


def entries(text, expected, label):
    rows = re.findall(r"^(\d+[A-Z]?)\. (.*)$", text, re.M)
    check([key for key, _ in rows] == expected, label + " order")
    check(all(body.strip() for _, body in rows), label + " empty item")
    return rows


def check_cases():
    for stem in ("writing-prompts", "acceptance-cases"):
        page = SKILL / "tests" / (stem + ".md")
        rel = page.relative_to(ROOT)
        legacy = at_commit(V215, rel).decode()
        old = at_commit(V220, rel).decode()
        check(legacy.replace("v2.1.5", "v2.2.0", 1) == old, "historical cases")
        order = list(map(str, range(1, 97))) + (["96B"] if stem == "writing-prompts" else [])
        original = entries(old, order, stem + " v2.2.0")
        order.extend(map(str, range(97, 104)))
        previous = entries(at_commit(V221, rel).decode(), order, stem + " v2.2.1")
        check(previous[:len(original)] == original, stem + " changed in v2.2.1")
        order.extend(map(str, range(104, 116)))
        inherited = entries(at_commit(V240, rel).decode(), order, stem + " v2.4.0")
        order.extend(map(str, range(116, 126)))
        released = entries(at_commit(V241, rel).decode(), order, stem + " v2.4.1")
        check(released[:len(inherited)] == inherited, stem + " changes to v2.4.0 item")
        check(released[:len(previous)] == previous, stem + " changes to v2.2.1 item")
        order.extend(map(str, range(126, 144)))
        baseline = at_commit(V250, rel).decode()
        previous = entries(baseline, order, stem + " v2.5.0")
        check(previous[:len(released)] == released, stem + " changes to v2.4.1 item")
        order.extend(map(str, range(144, 172)))
        current = page.read_text(encoding="utf-8")
        entries(current, order, stem)
        check(current.startswith(baseline.replace("v2.5.0", "v" + VERSION, 1).rstrip() + "\n"),
              stem + " changes to v2.5.0 text")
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
    print("Inherited 143 cases plus a separate follow-up 96B. Added 28.")


def headings(path, expected):
    raw = path.read_text(encoding="utf-8")
    ids = re.findall(r"^## ([A-Z]?\d+[B]?) *$", raw, re.M)
    check(ids == expected, (path, ids))
    answers = re.split(r"^## [A-Z]?\d+B? *$", raw, flags=re.M)[1:]
    check(all(a.strip() for a in answers), path)


def check_v220():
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
        check(digest(old.read_bytes() if old.exists() else at_commit(V220, name)) == checksum, name)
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
        check(digest(old.read_bytes() if old.exists() else at_commit(V220, name)) == checksum, name)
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


def input_paths():
    paths = [SKILL / "SKILL.md", SKILL / "agents/openai.yaml",
             *(SKILL / "references").glob("*.md"), *(SKILL / "tests").glob("*.md")]
    return {path.relative_to(ROOT).as_posix() for path in paths if path.name != "reader-review.md"}


def check_inputs(record, read):
    expected = input_paths()
    for line in record.read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        check(name in expected, f"{record.name}: duplicate or unexpected file {name}")
        expected.remove(name)
        check(digest(read(name)) == checksum, f"{record.name}: {name}")
    check(not expected, f"{record.name}: missing {sorted(expected)}")


def check_v221():
    folder = ROOT / "validation/v2.2.1"

    def first_input(name):
        snapshot = folder / "first" / (Path(name).name + ".txt")
        return snapshot.read_bytes() if snapshot.is_file() else at_commit(V221, name)

    check_inputs(folder / "protocol.sha256", first_input)
    reg = folder / "regression"
    for a, b in ((1,36), (37,72), (73,96), (97,103)):
        filename = f"{a:02}-{b}.md"
        ids = list(map(str, range(a,b+1)))
        headings(reg / filename, ids)
        table = (reg / ("read-"+filename)).read_text(encoding="utf-8")
        rows = re.findall(r"^\| *(\d+) *\| *(通过|复测) *\| *([^|\n]+)\|$", table, re.M)
        check([row[0] for row in rows] == ids, filename + " reviews")
        check(all(row[2].strip() for row in rows), filename + " missing review")
        print("v2.2.1", filename, "first-pass decisions:", sum(row[1]=="通过" for row in rows), "/", len(rows))
    headings(reg / "96B.md", ["96B"])
    checksum, name = (reg / "initial.sha256").read_text().strip().split("  ", 1)
    check(name == "73-96.md" and digest((reg / name).read_bytes()) == checksum, "pre-96B")
    for record in ("recheck.sha256", "blind.sha256"):
        for line in (folder / record).read_text().splitlines():
            checksum, name = line.split("  ", 1)
            data = at_commit(V221, name) if name.startswith("skills/") else (ROOT / name).read_bytes()
            check(digest(data) == checksum, name)
    headings(folder / "new-prompts.md", ["E1", "E2", "E3"])
    headings(reg / "rerun.md", "14 26 27 45 90 102 E1 E2 E3".split())
    headings(reg / "final-seven.md", list(map(str,range(97,104))))
    import mask_results
    for name, text in mask_results.materials().items():
        check((folder / name).read_bytes() == text.encode(), name)
    check((folder / "report.md").read_bytes() == mask_results.report().encode(),
          "v2.2.1 blind review summary")
    print("v2.2.1 writing files and review records checked. Scores are read from reviews.")


def read_decisions(text):
    lines = text.splitlines()
    check(lines[:1] == ["id\tdecision\treason"], "decisions.tsv header")
    rows = [line.split("\t") for line in lines[1:]]
    check([row[0] for row in rows] == list(map(str, range(1, 116))), "decisions.tsv case order")
    for row in rows:
        check(len(row) == 3 and row[1] in ("pass", "revise") and row[2].strip(),
              f"decisions.tsv: invalid review for {row[0]}")
    return [row[1] for row in rows]


def check_v230():
    folder = ROOT / "validation/v2.3.0"
    def first_input(name):
        original = folder / "first" / (Path(name).name + ".txt")
        return original.read_bytes() if original.is_file() else at_commit(V230, name)
    check_inputs(folder / "input.sha256", first_input)
    def second_input(name):
        snapshot = folder / "second" / (Path(name).name + ".txt")
        return snapshot.read_bytes() if snapshot.is_file() else at_commit(V230, name)
    check_inputs(folder / "second.sha256", second_input)
    check_inputs(folder / "final.sha256", lambda name: at_commit(V230, name))
    check((folder / "first.sha256").read_text() ==
          digest((folder / "73-103.md").read_bytes()) + "  73-103.md" + chr(10), "pre-96B")
    headings(folder / "retest.md", "24 83 93 95 99 102 107 111 T1 T2 T3".split())
    extra = (folder / "extra.md").read_text(encoding="utf-8")
    check(re.findall(r"^(T[0-9]+)\. \S.*$", extra, re.M) == ["T1", "T2", "T3"], "transfer prompts")
    headings(folder / "final.md", "24 95 107 111 112 T4 T5".split())
    extra_new = (folder / "additional.md").read_text(encoding="utf-8")
    check(re.findall(r"^(T[0-9]+)\. \S.*$", extra_new, re.M) == ["T4", "T5"], "additional prompts")
    decisions = read_decisions((folder / "decisions.tsv").read_text(encoding="utf-8"))
    headings(folder / "96B.md", ["96B"])
    for first, last in GROUPS:
        headings(folder / f"{first:02}-{last}.md", list(map(str, range(first, last + 1))))
    print(f"v2.3.0 first-pass reviews (96B counted with 96):")
    for first, last in (*GROUPS, (1, 103), (1, 115)):
        group = decisions[first - 1:last]
        print(f"{first:02}-{last}: {group.count('pass')} pass, {group.count('revise')} revise, {len(group)} total")


def verify_lines(manifest, base, expected, revision=None):
    names = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        checksum, rel = line.split("  ", 1)
        check(rel in expected and rel not in names, rel)
        names.append(rel)
        data = at_commit(revision, (base/rel).relative_to(ROOT)) if revision else (base/rel).read_bytes()
        check(digest(data) == checksum, rel)
    check(set(names) == set(expected), str(manifest))


def check_v240():
    from mask_readers import HERE, read, materials
    for rel in ["scripts/read_sections.py","LICENSE",*map(str,(
        p.relative_to(SKILL) for p in SKILL.rglob("*.md")
        if p.parent.name in ("references","tests") and p.name != "reader-review.md"))]:
        old = at_commit(V230, (SKILL / rel).relative_to(ROOT))
        check(at_commit(V240, (SKILL / rel).relative_to(ROOT)) ==
              (old.replace(b"v2.3.0", b"v2.4.0", 1) if rel.endswith(".md") else old), rel)
    from experiments import snapshot
    from mask_readers import matched
    for version in ['v2.3.1','v2.3.2','candidate']:
        snapshot(version)
    candidate = HERE / 'candidate/SHA256SUMS.txt.txt'
    old_paths = dict(line.split('  ',1)[::-1] for line in (HERE/'frozen.sha256').read_text().splitlines())
    for f,expected in old_paths.items():
        source = candidate if f=='skills/academic-narrative-writing/SHA256SUMS.txt' else ROOT/f
        check(digest(source.read_bytes())==expected,f)
    check(set(old_paths)=={'skills/academic-narrative-writing/SHA256SUMS.txt',
         'validation/v2.4.0/protocol.md','validation/v2.4.0/held/sealed.sha256'},'candidate')
    verify_lines(HERE/'final.sha256',ROOT,['validation/v2.4.0/protocol.md',
        'validation/v2.4.0/frozen.sha256','skills/academic-narrative-writing/SHA256SUMS.txt'], V240)
    check((HERE/'final.sha256').read_bytes() == at_commit(V240,'validation/v2.4.0/final.sha256'), 'v2.4.0 archive')
    pairs,decode=matched()
    check(pairs==read(HERE/'held/pairs.json') and decode==read(HERE/'held/pair-key.json'), 'paired')
    for q,d in read(HERE/'held/paired.json').items():
        print('paired',q,[decode[q][x] for x in d['pick']])
    verify_lines(HERE/'regression/long.sha256',HERE/'regression',['long.md'])
    verify_lines(HERE/'transfer/sealed.sha256',HERE/'transfer',['tasks.json','reader.json'])
    check([*read(HERE/'transfer/tasks.json')]==['Q1','Q2','Q3','Q4'],'transfer')
    from mask_readers import transfer
    masked,codes=transfer()
    t=HERE/'transfer'
    for case,answers in masked.items():
        check(list(answers.items())==list(read(t/'anonymous.json')[case].items()), case)
        check(list(reversed(list(answers.items())))==list(read(t/'reverse.json')[case].items()),case)
    check(codes==read(t/'key.json'), 'transfer key')
    for label in ('read','read2'):
        decisions=read(t/(label+'.json'))
        check(set(decisions)==set(codes),label)
        for case,d in decisions.items():
            check(isinstance(d['pick'],list) and len(set(d['pick']))==len(d['pick']) and d['note'].strip(),case)
            print('transfer',label,case,[codes[case][k] for k in d['pick']])
    headings(HERE/'final/edited.md',['26','47','111'])

    for stage in ["pilot","held"]:
        base=HERE / stage
        expected=["tasks.json","reader.json"]
        if stage=="held":
            expected.append("follow.json")
            for arm in ["base","free","release"]:
                verify_lines(base / (arm+".sha256"),base,[arm+".json"])
        verify_lines(base / "sealed.sha256",base,expected)
        rows,key = materials(stage)
        check(read(base / "key.json") == key, "key")
        original=read(base / "anonymous.json")
        check(list(original)==list(key), "order")
        for row in rows:
            check(list(original[row["id"]].items()) == list(row["texts"].items()), "anonymous copy")
        for report in (["read"] if stage=="pilot" else ["read","read2"]):
            decisions = read(base / (report+".json"))
            check(set(decisions)==set(key), report)
            print(stage,report)
            for k,d in decisions.items():
                check(isinstance(d["pick"],list) and len(set(d["pick"]))==len(d["pick"])
                      and d["note"].strip(),k)
                print(k,[key[k][code] for code in d["pick"]])
    check_run(HERE / "regression")
    check_run(HERE / "final")


def check_run(group):
    for a,b in [(1,36),(37,72),(73,96),(97,115)]:
        headings(group/f"{a:02}-{b}.md",list(map(str,range(a,b+1))))
    headings(group/"96B.md",["96B"])
    verify_lines(group / "initial.sha256", group, ["73-96.md"])
    decisions=read_decisions((group / "decisions.tsv").read_text(encoding="utf-8"))
    print("v2.4.0",group.name,decisions.count("pass"),"pass",decisions.count("revise"),"revise")


def check_v250():
    """Run the original verifier on its own package, scripts and frozen records."""
    skill = SKILL.relative_to(ROOT).as_posix()
    records = "validation/v2.5.0"
    scripts = ["validation/" + name + ".py" for name in
               ("verify_v250", "comparison250", "comparison", "reader_trial")]
    data = subprocess.check_output(
        ["git", "archive", "--format=zip", V250, skill, records, *scripts], cwd=ROOT)
    # The original verifier calls git show for v2.4.1. Keep its working
    # directory inside this checkout so those historical reads still work.
    with TemporaryDirectory(dir=ROOT / "validation") as tmp:
        snapshot = Path(tmp)
        with zipfile.ZipFile(BytesIO(data)) as source:
            source.extractall(snapshot)
        folder = ROOT / records
        index = folder / "reviewed.sha256"
        check(folder.resolve() == folder, folder)
        paths = list(folder.rglob("*"))
        check(not any(path.is_symlink() for path in paths), "linked v2.5.0 record")
        check(index.read_bytes() == (snapshot / records / index.name).read_bytes(), index)
        verify_lines(index, folder, [path.relative_to(folder).as_posix() for path in paths
                                     if path.is_file() and path != index])
        payload = snapshot / skill
        names = [p.relative_to(payload).as_posix() for p in payload.rglob("*") if p.is_file()]
        names.remove("SHA256SUMS.txt")
        check(len(names) == 24, "v2.5.0 payload")
        verify_lines(payload / "SHA256SUMS.txt", payload, names)
        subprocess.run([sys.executable, "-B", "-E", "-s", "-c",
                        "import verify_v250; verify_v250.check_current()"],
                       cwd=snapshot / "validation", check=True)


def content():
    manifest = at_commit(V221, (SKILL / "SHA256SUMS.txt").relative_to(ROOT)).decode()
    expected = {line.split("  ", 1)[1] for line in manifest.splitlines()}
    check(len(expected) == 22, "payload count")
    expected.update(["scripts/route.py","references/reader-review.md"])
    released = at_commit(V250, (SKILL / "SHA256SUMS.txt").relative_to(ROOT)).decode()
    check(expected == {line.split("  ", 1)[1] for line in released.splitlines()},
          "v2.5.0 payload names")
    files = {}
    check(SKILL.resolve() == SKILL, "linked skill directory")
    for path in sorted(SKILL.rglob("*")):
        check(not path.is_symlink(), path)
        if path.is_dir() or path == SKILL / "SHA256SUMS.txt":
            continue
        name = path.relative_to(SKILL).as_posix()
        check(path.is_file() and name in expected, f"unexpected payload: {name}")
        files[name] = path.read_bytes()
    check(files.keys() == expected, f"missing files: {sorted(expected - files.keys())}")
    for name in ("ATTRIBUTION.md", "LICENSE"):
        check(files[name] == (ROOT / name).read_bytes(), name)
    for rel, data in files.items():
        if rel.startswith(("references/", "tests/")):
            check(("v"+VERSION).encode() in data[:240], rel)
    for name in ("SKILL.md", "agents/openai.yaml", "README.md", "ATTRIBUTION.md", "CHANGELOG.md"):
        check(VERSION.encode() in files[name][:500], name)
    check(f'  version: "{VERSION}"'.encode() in files["SKILL.md"].splitlines(), "skill metadata")
    check(f'  display_name: "Academic Narrative Writing v{VERSION}"'.encode()
          in files["agents/openai.yaml"].splitlines(), "display version")
    for name in ("SKILL.md", "references/style-charter.md", "references/scientific-judgment.md"):
        check(len(files[name]) < 6500, name)
    check_specialties(files)
    index = "".join(f"{digest(data)}  {name}\n" for name, data in files.items())
    files["SHA256SUMS.txt"] = index.encode()
    return files


def check_specialties(files):
    """Replay historical text checks and allow revisions within the current sections."""
    def reference(revision, rel):
        return at_commit(revision, (SKILL / rel).relative_to(ROOT)).decode()

    for name in ("methods-reporting", "results-reporting"):
        rel = "references/" + name + ".md"
        old = reference(V215, rel).replace("v2.1.5", "v2.2.0", 1).splitlines()
        historic = reference(V220, rel)
        live = iter(historic.splitlines())
        check(all(line in live for line in old), "historical specialty: " + name)
        previous = reference(V221, rel)
        if name == "methods-reporting":
            check(historic.replace("v2.2.0", "v2.2.1", 1) == previous, name)
        else:
            for heading in ("多个比较怎样读得清", "给首句减负", "从统计结果回到所测对象",
                            "不同证据能说多远", "多阶段研究怎样承接"):
                part = historic.split("## "+heading+"\n", 1)[1].split("\n## ", 1)[0]
                check("## "+heading+"\n"+part in previous, heading)
            rows = iter(previous.splitlines())
            check(all(row in rows for row in historic.splitlines()
                      if row.startswith("|") and not row.startswith("| 实际执行偏离")), name)
        sections = re.split(r"^## .+$", files[rel].decode(), flags=re.M)[1:]
        check(sections and all(section.strip() for section in sections), "empty section: " + rel)
    old_charter = reference(V215, "references/style-charter.md")
    old_details = old_charter.split("### 2.2 ", 1)[1].split("## 三、", 1)[0]
    pages = ["references/"+n+".md" for n in ("composition","observations")]
    historic = "\n".join(reference(V220, n) for n in pages)
    for line in old_details.splitlines()[1:]:
        if line and not line.startswith("#"):
            check(line.replace("**v2.0 增补：**", "") in historic, "missing historical content")
    for name in pages:
        old = reference(V220, name)
        previous = reference(V221, name)
        current = files[name].decode()
        parts = r"^### 2\.(\d+) "
        check(re.findall(parts, old, re.M) == re.findall(parts, previous, re.M)
              == re.findall(parts, current, re.M), name)
        clauses = re.split(r"^### 2\.\d+ .+$", current, flags=re.M)[1:]
        check(all(clause.strip() for clause in clauses), "empty clause: " + name)
        before, after = [re.split(parts, data, flags=re.M) for data in (old, previous)]
        for number, a, b in zip(before[1::2], before[2::2], after[2::2]):
            if int(number) not in {8, 19, 20, 24, 29}:
                check(a == b, "unrelated change to clause 2." + number)
    material = "\n".join(files[n].decode() for n in pages)
    check(re.findall(r"^### 2\.(\d+) ", material, re.M) == list(map(str,range(2,33))), "clauses")


def check_references(files):
    paths = [SKILL / name for name in files]
    paths += list(ROOT.glob("*.md")) + list((ROOT / "validation").rglob("*.md"))
    links = 0
    for path in paths:
        if path.suffix != ".md":
            continue
        for url in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if url.startswith(("https://", "http://")):
                continue
            target = path if url.startswith("#") else (path.parent / url.split("#")[0]).resolve()
            scope = SKILL if SKILL in path.parents else ROOT
            check(target.is_file() and scope in target.parents, f"{path.name} -> {url}")
            if "#" in url:
                title = url.split("#", 1)[1]
                check(re.search(r"^#{1,6} " + re.escape(title) + "$", target.read_text(), re.M), url)
            links += 1
    print(f"Resolved relative Markdown links: {links}")


def archive(directory, files):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{NAME}-public-v{VERSION}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as z:
        for rel, data in sorted(files.items()):
            info = zipfile.ZipInfo(NAME + "/" + rel, (2027, 1, 2, 0, 0, 0))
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
    bundle = content()
    check_cases()
    check_historical_manifests()
    check_v220()
    check_v221()
    check_v230()
    check_v240()
    from verify_v241 import check_v241
    check_v241(V241)
    check_v250()
    from verify_v260 import check_current
    check_current()
    import confirmation260
    confirmation260.check()
    check_references(bundle)
    check((SKILL / "SHA256SUMS.txt").read_bytes() == bundle["SHA256SUMS.txt"], "inner SHA256SUMS")
    if args.build:
        archive(args.build, bundle)
