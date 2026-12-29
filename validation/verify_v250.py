"""Replay the frozen v2.5.0 release, anonymization and exercise coverage."""
import re
from hashlib import sha256
from pathlib import Path
import subprocess
import comparison250 as c

ROOT = Path(__file__).resolve().parents[1]
D = c.DATA.parent
S = ROOT/'skills/academic-narrative-writing'
OLD = 'e0de440ce8bfa9cdfebdeef0cd3274e189b8780c'


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))


def inventory(path, base, paths, read=Path.read_bytes):
    expected = {f.relative_to(base).as_posix():sha256(read(f)).hexdigest() for f in paths}
    entries = [x.split('  ',1) for x in read(path).decode().splitlines()]
    require(len(entries)==len(expected) and {k:v for v,k in entries}==expected, path)


def check_current():
    H = c.DATA
    P = D/'pilot'
    R = D/'regression'
    inventory(D/'reviewed.sha256', D, [f for f in D.rglob('*')
              if f.is_file() and f != D/'reviewed.sha256'])
    inventory(D/'frozen.sha256', ROOT, [D/'protocol.md', H/'sealed.sha256',
              S/'SHA256SUMS.txt', P/'trial.sha256', P/'to-release.patch.txt'])
    inventory(H/'sealed.sha256', H, [H/'tasks.json', H/'reader.json'])
    require(tuple(c.load(H/'tasks.json')) == c.IDS, 'independent tasks')
    for name in ('base', 'free', 'final'):
        answers = c.load(H/(name+'.json'))
        require(set(answers) == set(c.IDS) and all(a.strip() for a in answers.values()),name)
    for name in ('base', 'initial', 'final'):
        content = (P/(name+'.md')).read_text()
        require(re.findall(r'^## (\d+)$',content,re.M) == list('12345'), name)
        require(all(t.strip() for t in re.split(r'^## \d+$',content,flags=re.M)[1:]), name)
    for name in ('writing-prompts','acceptance-cases'):
        f = S/'tests'/(name+'.md')
        previous = subprocess.check_output(
            ['git','show',OLD+':'+f.relative_to(ROOT).as_posix()],cwd=ROOT)
        require(f.read_bytes().startswith(previous.replace(b'v2.4.1',b'v2.5.0',1).rstrip()+b'\n'),f)
    for name in ('composition','observations','reporting-guidelines','anti-ai-patterns'):
        f = S/'references'/(name+'.md')
        previous = subprocess.check_output(
            ['git','show',OLD+':'+f.relative_to(ROOT).as_posix()],cwd=ROOT)
        require(f.read_bytes()==previous.replace(b'v2.4.1',b'v2.5.0',1),f)
    for a,b in [(1,36),(37,72),(73,96),(97,125),(126,143)]:
        text=(R/f'{a:02}-{b}.md').read_text()
        ids=re.findall(r'^## (\d+) *$',text,re.M)
        require(ids==list(map(str,range(a,b+1))), (a,b))
        require(all(part.strip() for part in re.split(r'^## \d+ *$',text,flags=re.M)[1:]),ids)
    inventory(R/'initial.sha256',R,[R/'73-96.md'])
    require(re.fullmatch(r'## 96B\s+\S.*',(R/'96B.md').read_text().strip(),re.S),'follow-up')
    table=(R/'decisions.tsv').read_text().splitlines()
    require(table[0]=='id\tdecision\treason',table[0])
    records=[row.split('\t') for row in table[1:]]
    require([i for i,_,_ in records]==list(map(str,range(1,144))), 'review order')
    require(all(d in ('pass','revise') and t.strip() for _,d,t in records),'missing review')
    edits = (R/'edits.md').read_text()
    edited = [i for i,d,_ in records if d=='revise']
    require(edited == re.findall(r'^## (\d+) *$', edits, re.M), 'edits must cover each revision once')
    require(all(section.strip() for section in re.split(r'^## \d+ *$',edits,flags=re.M)[1:]),'empty revision')
    for a,b in [(1,125),(126,143),(1,143)]:
        print(a,b,'revise',[i for i,d,_ in records[a-1:b] if d=='revise'])
    require(c.assign()==c.load(H/'key.json'),'key')
    for name,report in [('anonymous','read'),('reverse','read2')]:
        texts=c.anonymous(name=='reverse')
        saved=c.load(H/(name+'.json'))
        reviews=c.load(H/(report+'.json'))
        require(list(saved)==list(texts) and set(reviews)==set(texts),name)
        for q in texts:
            require(list(texts[q].items())==list(saved[q].items()), q)
            picks=reviews[q]['pick']
            require(isinstance(picks,list) and len(picks)==len(set(picks))
                    and reviews[q]['note'].strip(),q)
            print(q,report,[c.assign()[q][x] for x in picks])
