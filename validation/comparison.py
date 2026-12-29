"""Recreate the v2.4.1 masked sets and decode a local, anonymous open-text trial."""
from pathlib import Path
from itertools import permutations
import argparse
import json
import random

from reader_trial import build, unique_pairs

DATA = Path(__file__).resolve().parent / 'v2.4.1/held'
SEED = 241028
ARMS = ('base', 'free', 'final')
IDS = tuple(f'H{i}' for i in range(1, 7))


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_pairs)


def assign(seed=SEED):
    # Each arm occurs twice in each position, and twice under each visible letter.
    rng = random.Random(seed)
    visible = list(permutations('ABC'))
    rng.shuffle(visible)
    options = list(permutations(ARMS))
    for _ in range(1000):
        rng.shuffle(options)
        key = {q: dict(zip(codes, names)) for q, codes, names in zip(IDS, visible, options)}
        if all(sum(row[x] == arm for row in key.values()) == 2 for x in 'ABC' for arm in ARMS):
            return key
    raise ValueError('order assignment')


def rows(rotation=0, reverse=False, *, data=DATA, seed=SEED):
    key = assign(seed)
    questions = load(data / 'reader.json')
    texts = {a:load(data / (a+'.json')) for a in ARMS}
    if any(set(d) != set(IDS) for d in [questions, *texts.values()]):
        raise ValueError('unexpected task set')
    result = []
    for q in IDS:
        labels = list(key[q])
        order = labels[rotation:]+labels[:rotation]
        if reverse:
            order.reverse()
        result.append(dict(id=q, question=questions[q]['question'],
                           texts={x:texts[key[q][x]][q] for x in order}))
    return result


def anonymous(reverse=False):
    return {r['id']:r['texts'] for r in rows(reverse=reverse)}


def unpack(export, *, schema='reader-reference-v1', version='v2.4.1', data=DATA, seed=SEED):
    if export.get('schema') != schema:
        raise ValueError(f'expected {version} open-text trial')
    records = export['records']
    key = assign(seed)
    if [r['id'] for r in records] != list(IDS):
        raise ValueError('unexpected records')
    options = [[list(r['texts']) for r in rows(i, data=data, seed=seed)] for i in range(3)]
    if [r['order'] for r in records] not in options:
        raise ValueError('unrecognized order')
    out = []
    for r in records:
        q = r['id']
        if r['first_code'] != r['order'][0]:
            raise ValueError('unexpected initial code')
        if r['status'] != 'completed':
            continue
        if not r['answer_locked'] or bool(r['answer'].strip()) == bool(r['unclear']):
            raise ValueError('missing or ambiguous response')
        if set([r['first_code'], *r['comparison_order']]) != set('ABC'):
            raise ValueError('incomplete comparison')
        selected = r['preference']['codes']
        if len(set(selected)) != len(selected) or not set(selected) <= set('ABC'):
            raise ValueError('unknown choice')
        if r['preference']['kind'] != ('none' if not selected else 'one' if len(selected)==1 else 'tie'):
            raise ValueError('invalid selection')
        if [s['code'] for s in r['ratings']] != r['order']:
            raise ValueError('invalid rating order')
        out.append(dict(id=q, first=key[q][r['first_code']], unclear=r['unclear'],
                        preferred=[key[q][c] for c in selected], versions=key[q],
                        burden={key[q][s['code']]:s['burden'] for s in r['ratings']}))
    return out


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('file', type=Path)
    group = cli.add_mutually_exclusive_group()
    group.add_argument('--read-export', action='store_true')
    group.add_argument('--rotation', type=int, choices=[0,1,2], default=0)
    args = cli.parse_args()
    if args.read_export:
        print(json.dumps(unpack(load(args.file)),ensure_ascii=False,indent=2))
    else:
        page = build(rows(args.rotation),reference=True)
        with args.file.open('x',encoding='utf-8',newline='\n') as f:
            f.write(page)
