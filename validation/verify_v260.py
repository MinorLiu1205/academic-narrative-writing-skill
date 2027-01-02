"""Check the v2.6.0 inventories, writing coverage and masked reading records."""
from itertools import permutations
from pathlib import Path
import random
import re

from comparison import load
from verify_v250 import inventory, require

ROOT = Path(__file__).resolve().parents[1]
IDS = tuple(f"Q{i:02}" for i in range(1, 11))
ARMS = ("base", "free", "final")
LETTERS = ("A", "B", "C")
SEED = 260102
GROUPS = ((1, 36), (37, 72), (73, 96), (97, 125), (126, 143), (144, 171))


def assign():
    """Use all six permutations, one balanced block of three, and one extra row."""
    rng = random.Random(SEED)
    orders = list(permutations(ARMS))
    start = rng.choice(orders)
    extra = rng.choice(orders)
    orders.extend(start[i:] + start[:i] for i in range(3))
    orders.append(extra)
    rng.shuffle(orders)
    return {q: dict(zip(LETTERS, order)) for q, order in zip(IDS, orders)}


def nonempty(value):
    return isinstance(value, str) and value.strip()


def check_held(folder):
    inventory(folder / "sealed.sha256", folder, [folder / "tasks.json", folder / "reader.json"])

    def read(name):
        data = load(folder / f"{name}.json")
        require(isinstance(data, dict) and set(data) == set(IDS), name + " question IDs")
        return data

    texts = {name: read(name) for name in ("tasks", "reader", *ARMS)}
    for name, answers in texts.items():
        for q, answer in answers.items():
            require(nonempty(answer), f"{name} {q} missing text")
    key = read("key")
    require(key == assign(), "key does not match seeded assignment")
    forward = read("anonymous")
    backward = read("reverse")
    require(tuple(forward) == IDS and tuple(backward) == IDS[::-1], "masked question order")
    for q, row in key.items():
        expected = {letter: texts[arm][q] for letter, arm in row.items()}
        require(forward[q] == expected and tuple(forward[q]) == LETTERS, f"anonymous {q}")
        require(isinstance(backward[q], dict)
                and list(backward[q].items()) == list(reversed(list(forward[q].items()))),
                f"reverse {q}")
    for name in ("read", "read2"):
        reviews = read(name)
        for q in IDS:
            row = reviews[q]
            require(isinstance(row, dict) and set(row) == {"pick", "note"}
                    and nonempty(row["note"]), f"{name} {q} review")
            picks = row["pick"]
            require(isinstance(picks, list) and all(x in LETTERS for x in picks)
                    and len(set(picks)) == len(picks), f"{name} {q} selection")
            print("v2.6.0", q, name, [key[q][code] for code in picks])


def answers(path, expected):
    sections = re.split(r"^## (\d+[A-Z]?) *$", path.read_text(encoding="utf-8"), flags=re.M)
    require(sections[1::2] == expected, f"{path} question order")
    for q, body in zip(sections[1::2], sections[2::2]):
        require(body.strip(), f"{path} empty answer {q}")


def check_regression(folder):
    for first, last in GROUPS:
        answers(folder / f"{first:02}-{last}.md", list(map(str, range(first, last + 1))))
    inventory(folder / "initial.sha256", folder, [folder / "73-96.md"])
    answers(folder / "96B.md", ["96B"])
    lines = (folder / "decisions.tsv").read_text(encoding="utf-8").splitlines()
    require(lines[:1] == ["id\tdecision\treason"], "decisions.tsv header")
    rows = [line.split("\t") for line in lines[1:]]
    require([row[0] for row in rows] == list(map(str, range(1, 172))), "decisions.tsv order")
    for row in rows:
        require(len(row) == 3 and row[1] in ("pass", "revise") and row[2].strip(),
                f"decisions.tsv invalid review {row[0]}")
    answers(folder / "edits.md", [q for q, decision, _ in rows if decision == "revise"])
    for first, last in ((1, 143), (144, 171), (1, 171)):
        group = rows[first - 1:last]
        edits = [q for q, decision, _ in group if decision == "revise"]
        print(f"v2.6.0 {first}-{last}: {len(group) - len(edits)} pass, {len(edits)} revise", edits)


def check_current(root=ROOT):
    folder = root / "validation/v2.6.0"
    index = folder / "reviewed.sha256"
    require(folder.resolve() == folder, "linked v2.6.0 records")
    paths = list(folder.rglob("*"))
    for path in paths:
        require(not path.is_symlink() and (path.is_dir() or path.is_file()), path)
    inventory(index, folder, [path for path in paths if path.is_file() and path != index])
    inventory(folder / "frozen.sha256", root,
              [folder / "protocol.md", folder / "held/sealed.sha256",
               root / "skills/academic-narrative-writing/SHA256SUMS.txt"])
    check_regression(folder / "regression")
    check_held(folder / "held")


if __name__ == "__main__":
    check_current()
