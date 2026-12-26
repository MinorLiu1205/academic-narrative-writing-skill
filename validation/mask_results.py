"""Recreate the v2.2.1 comparison from three sets of fictional manuscripts."""
import hashlib
import json
from pathlib import Path
from random import Random
import re

ROOT = Path(__file__).resolve().parent / "v2.2.1"
SOURCES = ("regression/97-103.md", "plain.md", "previous.md")
IDS = [str(i) for i in range(97, 104)]


def materials():
    seed = 22197
    rng = Random(seed)
    texts, digests, key, lines = {}, {}, {}, []
    labels = iter(rng.sample(range(1000, 10000), len(IDS) * len(SOURCES)))
    for file in SOURCES:
        raw = (ROOT / file).read_bytes()
        digests[file] = hashlib.sha256(raw).hexdigest()
        parts = re.split(r"^## (\d+) *$", raw.decode("utf-8"), flags=re.M)
        if parts[0].strip() or parts[1::2] != IDS or not all(p.strip() for p in parts[2::2]):
            raise ValueError(file)
        texts[file] = dict(zip(IDS, map(str.strip, parts[2::2])))
    for number in IDS:
        for file in rng.sample(SOURCES, len(SOURCES)):
            label = "R" + str(next(labels))
            key[label] = [number, file]
            lines.extend([f"## {number} / {label}", texts[file][number]])
    return {
        "masked.md": "\n\n".join(lines) + "\n",
        "key.json": json.dumps(dict(seed=seed, sha256=digests, rows=key), indent=2) + "\n",
    }


if __name__ == "__main__":
    for name, body in materials().items():
        with (ROOT / name).open("x", encoding="utf-8") as out:
            out.write(body)


def report():
    """Recreate the per-case decisions, preserving ties and disagreements."""
    names = dict(zip(SOURCES, ("新版首轮", "无技能", "旧版")))
    assignments = json.loads(materials()["key.json"])["rows"]
    output = ["# 七题匿名比较", "",
              "各列按题记录入选稿件。多名并列时均计入，三组计数无需相加为七。",
              "", "| 题号 | 评阅一首选 | 评阅二首选 |", "|---|---|---|"]
    preferred = {number: [] for number in IDS}
    totals = []
    for filename in ("ratings.md", "ratings-2.md"):
        text = (ROOT / filename).read_text(encoding="utf-8")
        rows = re.findall(r"^\| *(R\d+) *\| *(通过|复测) *\| *(是|否) *\| *([^|\n]+)\|$", text, re.M)
        if [row[0] for row in rows] != list(assignments):
            raise ValueError(filename)
        counts = {file: [0, 0] for file in SOURCES}
        for number in IDS:
            picks = []
            for label, status, chosen, reason in rows:
                item, file = assignments[label]
                if item != number:
                    continue
                if not reason.strip() or (status == "复测" and chosen == "是"):
                    raise ValueError((filename, label))
                counts[file][0] += int(status == "通过")
                if chosen == "是":
                    counts[file][1] += 1
                    picks.append(names[file])
            preferred[number].append("、".join(picks) or "无")
        totals.append(counts)
    for number in IDS:
        output.append("| " + " | ".join([number]+preferred[number]) + " |")
    output.extend(["", "| 条件 | 评阅一达标 | 评阅一首选 | 评阅二达标 | 评阅二首选 |",
                   "|---|---:|---:|---:|---:|"])
    for file, name in names.items():
        cells = [str(x)+"/7" for result in totals for x in result[file]]
        output.append("| " + " | ".join([name]+cells) + " |")
    return "\n".join(output) + "\n"
