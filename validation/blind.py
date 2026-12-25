"""Prepare and score one judge's blinded review. Requires Python 3.9+, stdlib only.

Use only public fictional answers. Each arm has one UTF-8 Markdown file with
ten sections headed ## B01 through ## B10. Use ### for subheadings. Remove
authorship clues from the prose before preparation. Inspect masked.md before
sharing only that file and blank.csv. Keep the seed, key and sources private
until scores are locked. Seeded shuffling supports replay, not secrecy.
"""

import argparse
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import random
import re
import sys


ARMS = ("baseline", "legacy", "candidate")
CASES = tuple(f"B{i:02}" for i in range(1, 11))
FIELDS = ["id", "J", "F", "U", "reason"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def parse_answers(name, raw):
    sections = {}
    body = []
    fence = None
    for line in raw.decode("utf-8-sig").splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"[ \t]*", line):
                fence = None
        elif match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            mark = match[1]
            fence = mark[0] + "{%d,}" % len(mark)
        elif re.match(r" {0,3}#{1,2}(?:\s|$)", line):
            heading = re.fullmatch(r" {0,3}##[ \t]+(B\d{2})(?:[ \t].*)?", line)
            if not heading or heading[1] not in CASES or heading[1] in sections:
                raise ValueError(f"{name}: unexpected or repeated heading {line!r}")
            body = sections[heading[1]] = []
            continue
        if not sections and line.strip():
            raise ValueError(f"{name}: unexpected text before first case")
        body.append(line)
    if fence:
        raise ValueError(f"{name}: unclosed code fence")
    answers = {}
    for case in CASES:
        answer = "\n".join(sections.get(case, [])).strip("\n")
        if not answer.strip():
            raise ValueError(f"{name}: missing or empty {case}")
        answers[case] = answer
    return answers


def assignment(seed):
    rng = random.Random(seed)
    ids = iter(rng.sample(range(2**32), len(CASES) * len(ARMS)))
    rows = []
    for case in CASES:
        order = list(ARMS)
        rng.shuffle(order)
        for arm in order:
            rows.append({"id": f"R{next(ids):08X}", "case": case, "arm": arm})
    return rows


def materials(source, seed):
    files = {arm: (source / f"{arm}.md").read_bytes() for arm in ARMS}
    answers = {arm: parse_answers(f"{arm}.md", data) for arm, data in files.items()}
    rows = assignment(seed)
    masked = ["# Blind review"]
    sheet = io.StringIO(newline="")
    writer = csv.writer(sheet, lineterminator="\n")
    writer.writerow(FIELDS)
    for row in rows:
        case, arm, label = row["case"], row["arm"], row["id"]
        masked.extend([f"## {case} / {label}", answers[arm][case]])
        writer.writerow([label, "", "", "", ""])
    payload = {"masked.md": ("\n\n".join(masked) + "\n").encode(),
               "blank.csv": sheet.getvalue().encode()}
    key = {
        "format": 1, "seed": seed, "rows": rows,
        "source_sha256": {f"{arm}.md": digest(files[arm]) for arm in ARMS},
        "prepared_sha256": {name: digest(data) for name, data in payload.items()},
    }
    payload["key.json"] = (json.dumps(key, indent=2) + "\n").encode()
    return payload


def prepare(args):
    payload = materials(args.source, args.seed)
    args.dest.mkdir(parents=True, exist_ok=True)
    if any(args.dest.iterdir()):
        raise ValueError("destination must be new or empty")
    for name, data in payload.items():
        with (args.dest / name).open("xb") as stream:
            stream.write(data)
    print("Prepared 30 responses. Share only masked.md and blank.csv with the judge.")


def read_scores(raw, expected):
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("expected header id,J,F,U,reason")
    scores = {}
    for row in reader:
        if len(row) != len(FIELDS):
            raise ValueError(f"line {reader.line_num}: expected five columns")
        label, j, f, u, reason = (cell.strip() for cell in row)
        if label not in expected or label in scores:
            raise ValueError(f"line {reader.line_num}: unknown or duplicate id {label!r}")
        if {j, f, u} - {"0", "1"} or not reason:
            raise ValueError(f"{label}: J, F, U must be 0 or 1 and reason must be filled")
        scores[label] = (int(j), int(f), int(u), reason)
    if missing := expected - scores.keys():
        raise ValueError("missing ids: " + ", ".join(sorted(missing)))
    return scores


def report(key, scores, key_hash, score_hash, verified):
    lines = [
        "# Blind review results", "",
        "One judge evaluated 10 cases per arm. J = objective achieved, "
        "F = fatal violation, U = useful. The predefined pass rule is "
        "J = 1 and F = 0. U is counted independently. Results are descriptive.", "",
        "| Arm | Cases | Pass | J = 1 | F = 1 | U = 1 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    details = ["", "## Individual ratings", "",
               "| Case | Arm | ID | Pass | J | F | U | Reason |",
               "|---|---|---|---:|---:|---:|---:|---|"]
    labels = {(row["case"], row["arm"]): row["id"] for row in key["rows"]}
    totals = {arm: [0, 0, 0, 0] for arm in ARMS}
    for case in CASES:
        for arm in ARMS:
            label = labels[case, arm]
            j, f, u, reason = scores[label]
            passed = int(j == 1 and f == 0)
            for i, value in enumerate((passed, j, f, u)):
                totals[arm][i] += value
            note = html.escape(" ".join(reason.splitlines())).replace("|", "&#124;")
            details.append(f"| {case} | {arm} | {label} | {passed} | {j} | {f} | {u} | {note} |")
    for arm, counts in totals.items():
        lines.append(f"| {arm} | {len(CASES)} | " + " | ".join(map(str, counts)) + " |")
    lines.extend(details)
    lines.extend(["", "## SHA-256", "",
                  "Source files rechecked." if verified else "Source hashes recorded at preparation only.",
                  ""])
    hashes = {**key["source_sha256"], **key["prepared_sha256"],
              "key.json": key_hash, "submitted scores": score_hash}
    lines.extend(f"- {name} `{value}`" for name, value in hashes.items())
    return "\n".join(lines) + "\n"


def score(args):
    key_raw = (args.dest / "key.json").read_bytes()
    key = json.loads(key_raw)
    if (key["format"] != 1 or type(key["seed"]) is not int
            or key["rows"] != assignment(key["seed"])):
        raise ValueError("invalid format or inconsistent assignment in key.json")
    if (set(key["source_sha256"]) != {f"{a}.md" for a in ARMS}
            or not all(re.fullmatch("[a-f0-9]{64}", h) for h in key["source_sha256"].values())
            or set(key["prepared_sha256"]) != {"masked.md", "blank.csv"}):
        raise ValueError("invalid hash manifest")
    for name, saved_hash in key["prepared_sha256"].items():
        if digest((args.dest / name).read_bytes()) != saved_hash:
            raise ValueError(f"{name} changed since preparation")
    if args.source is not None and materials(args.source, key["seed"])["key.json"] != key_raw:
        raise ValueError("source replay did not match key.json")
    raw = args.scores.read_bytes()
    scores = read_scores(raw, {row["id"] for row in key["rows"]})
    result = report(key, scores, digest(key_raw), digest(raw), args.source is not None)
    with args.out.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(result)
    print("Scored 30 responses. Report written to", args.out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("--source", type=Path, required=True)
    prep.add_argument("--dest", type=Path, required=True)
    prep.add_argument("--seed", type=int, required=True)
    rate = sub.add_parser("score")
    rate.add_argument("--dest", type=Path, required=True)
    rate.add_argument("--scores", type=Path, required=True)
    rate.add_argument("--out", type=Path, required=True)
    rate.add_argument("--source", type=Path, help="verify original sources by replay")
    args = parser.parse_args()
    try:
        (prepare if args.action == "prepare" else score)(args)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
