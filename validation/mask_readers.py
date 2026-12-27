"""Replay anonymous reading orders for fictional exercises. No network or scoring model."""
from pathlib import Path
import json
import random
import itertools
import sys

HERE = Path(__file__).resolve().parent / 'v2.4.0'


def read(f):
    return json.loads(f.read_text(encoding='utf-8'))


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + '\n'


def materials(stage, offset=0):
    folder = HERE / stage
    arms = {'pilot':['split','base','solo','free'], 'held':['free','base','release']}[stage]
    entered = {name:read(folder / (name+'.json')) for name in arms}
    prompts = read(folder/'reader.json')
    ids = list(prompts)
    if stage == 'held':
        for arm, results in entered.items():
            more = read(folder / (arm+'-late.json'))
            assert list(more)==['H6b'] and 'H6b' not in results
            results.update(more)
    for arm, results in entered.items():
        assert set(results)==set(ids) and all(isinstance(x,str) and x.strip() for x in results.values()), arm
    rng = random.Random(713050 if stage == 'held' else 21735)
    orders = list(itertools.permutations(arms))
    rng.shuffle(orders)
    if stage == 'held':
        chosen = orders + [rng.choice(orders)]
    else:
        # random Latin square so each arm is first once
        row = list(orders[0])
        chosen = [row[i:]+row[:i] for i in range(len(row))]
    data, key = [], {}
    for i, item in enumerate(ids):
        group = list(chosen[i])
        codes = rng.sample('ABCDEFGHJKLMNPRSTUVWXYZ',len(group))
        key[item] = dict(zip(codes,group))
        order = codes[offset:]+codes[:offset]
        data.append({'id':item,'question':prompts[item]['question'],
                     'texts':{code:entered[key[item][code]][item] for code in order}})
    return data, key


def create(stage):
    rows,key = materials(stage)
    folder=HERE / stage
    for filename, data in [('key',key), ('anonymous',{r['id']:r['texts'] for r in rows})]:
        with (folder/(filename+'.json')).open('x',encoding='utf-8') as f:
            f.write(dump(data))


if __name__ == '__main__':
    create(sys.argv[1])


def matched():
    """Two versions of the same work, with position balanced across initial tasks."""
    folder = HERE / 'held'
    original = {**read(folder/'release.json'), **read(folder/'release-late.json')}
    revised = read(folder/'revision.json')
    if set(original) != set(revised):
        raise ValueError("Mismatched manuscripts")
    rng = random.Random(32379)
    flags = [True, False]*3
    rng.shuffle(flags)
    flags.append(rng.choice([True, False]))
    pairs, key = {}, {}
    for q, flag in zip(original,flags):
        names = ['draft','revision'][::1 if flag else -1]
        codes = rng.sample('ABCDEFGHJKLMNPRSTUVWXYZ',2)
        key[q] = dict(zip(codes,names))
        pairs[q] = {code:(original if name=='draft' else revised)[q]
                    for code,name in key[q].items()}
    return pairs,key


def transfer():
    base=HERE/'transfer'
    inputs={name:read(base/(name+'.json')) for name in ['free','base','final']}
    rng=random.Random(3438242)
    orders=list(itertools.permutations('ABC'))
    rng.shuffle(orders)
    names=['free','base','final']
    rng.shuffle(names)
    rows,key={},{}
    for i,q in enumerate(['Q1','Q2','Q3','Q4']):
        if i==3:
            rng.shuffle(names)
        key[q]=dict(zip(orders[i],names[i:]+names[:i]))
        rows[q]={k:inputs[arm][q] for k,arm in key[q].items()}
    return rows,key
