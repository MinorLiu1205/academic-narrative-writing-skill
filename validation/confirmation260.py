"""Reconstruct the first candidate's manifest and verify fresh, blinded responses."""
from hashlib import sha256
from pathlib import Path
import random
from comparison import load
from verify_v250 import require, inventory

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT/'validation/v2.6.0/confirmation'
SKILL = ROOT/'skills/academic-narrative-writing'
QUESTIONS = [f'S{i}' for i in range(1,9)]


def reconstruct(stage="first"):
    require(stage in ("first","intermediate"), stage)
    changes = load(FOLDER/'changes.json')
    manifest = []
    seen = set()
    for line in (SKILL/'SHA256SUMS.txt').read_text().splitlines():
        expected, path = line.split('  ',1)
        raw = (SKILL/path).read_bytes()
        require(sha256(raw).hexdigest() == expected, path)
        if path in changes:
            seen.add(path)
            edits = changes[path]
            if stage == "intermediate":
                edits = edits[-1:] if path=="SKILL.md" else []
            for before, after in reversed(edits):
                require(raw.count(after.encode()) == 1, 'ambiguous change in '+path)
                raw = raw.replace(after.encode(), before.encode())
        manifest.append(sha256(raw).hexdigest()+'  '+path+'\n')
    require(seen == set(changes), 'change inventory')
    frozen = FOLDER.parent/'frozen.sha256'
    first = (FOLDER/(stage+'.sha256')).read_text()
    require(first == frozen.read_text().replace(sha256((SKILL/'SHA256SUMS.txt').read_bytes()).hexdigest(),
                                               sha256(''.join(manifest).encode()).hexdigest()), 'first candidate')


def masked():
    arms = {a:load(FOLDER/(a+'.json')) for a in ('base','release')}
    for f in [*arms.values(), load(FOLDER/'tasks.json'), load(FOLDER/'reader.json')]:
        require(set(f) == set(QUESTIONS) and all(isinstance(x,str) and x.strip() for x in f.values()), 'items')
    codes = ['base','release']*4
    random.Random(260103).shuffle(codes)
    key = {q:{'A':first,'B':('release' if first=='base' else 'base')} for q,first in zip(QUESTIONS,codes)}
    return key, {q:{k:arms[arm][q] for k,arm in v.items()} for q,v in key.items()}


def check():
    from verify_v260 import answers
    reconstruct()
    reconstruct("intermediate")
    inventory(FOLDER/'sealed.sha256', FOLDER, [FOLDER/'tasks.json', FOLDER/'reader.json'])
    inventory(FOLDER/'pinned.sha256',ROOT, [FOLDER/'sealed.sha256',FOLDER/'plan.md',
                                           SKILL/'SHA256SUMS.txt',FOLDER/'changes.json'])
    answers(FOLDER/'replay.md',['97','101','106','160'])
    answers(FOLDER/"second.md",["97","101","106","160"])
    key, drafts = masked()
    require(load(FOLDER/'key.json') == key and load(FOLDER/'anonymous.json')==drafts, 'fresh blind pairs')
    edited = load(FOLDER/'edited.json')
    require(set(edited)==set(QUESTIONS) and all(isinstance(v,str) and v.strip() for v in edited.values()),
            'second reading coverage')
    compare = (FOLDER/'compare.md').read_text()
    for arm in ('base','release'):
        raw = load(FOLDER/(arm+'.json'))
        for q in ('S1','S3','S4','S6','S7'):
            require(raw[q] in compare, 'unattributed change to '+q)
    for name in ('read.json','read2.json'):
        verify_notes(key,load(FOLDER/name))


def verify_notes(key, notes):
    require(set(notes)==set(QUESTIONS), 'fresh evaluation')
    for q in QUESTIONS:
        rec = notes[q]
        require(isinstance(rec['note'],str) and rec['note'].strip() and
                rec['pick'] in ([],['A'],['B'],['A','B'],['B','A']), q)
        print(q,[key[q][k] for k in rec['pick']])


if __name__=='__main__':
    check()
