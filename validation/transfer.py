"""Recreate the anonymous transfer set. Python 3.9+, standard library."""
from pathlib import Path
from hashlib import sha256
from random import Random
import json
import re

ROOT = Path(__file__).resolve().parent / 'v2.2.0'
ARMS = ('extended/plain.md', 'extended/old.md', 'transfer-first.md', 'transfer-final.md')
CASES = [f'T{i:02}' for i in range(1, 7)]


def materials():
    all_text = {}
    hashes = {}
    for name in ARMS:
        raw = (ROOT / name).read_bytes()
        hashes[name] = sha256(raw).hexdigest()
        data = re.split(r'^## (T\d+) *$', raw.decode(), flags=re.M)
        if data[0].strip() or data[1::2] != CASES or not all(p.strip() for p in data[2::2]):
            raise ValueError(name)
        all_text[name] = dict(zip(CASES, (p.strip() for p in data[2::2])))
    seed = 221
    rng = Random(seed)
    labels = iter(rng.sample(range(1000, 10000), len(CASES)*len(ARMS)))
    lines, key = [], {}
    for case in CASES:
        for name in rng.sample(ARMS, len(ARMS)):
            label = 'D' + str(next(labels))
            key[label] = [case, name]
            lines.extend([f'## {case} / {label}', all_text[name][case]])
    return {'texts.md': '\n\n'.join(lines)+'\n',
            'allocation.json': json.dumps(dict(seed=seed, source_sha256=hashes, rows=key), indent=2)+'\n'}


if __name__ == '__main__':
    for name, text in materials().items():
        with (ROOT / 'extended' / name).open('x', encoding='utf-8') as f:
            f.write(text)
