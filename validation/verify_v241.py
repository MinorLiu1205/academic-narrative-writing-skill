"""Replay the frozen v2.4.1 release, anonymization and exercise coverage."""
import re
from hashlib import sha256
from pathlib import Path
import subprocess
import comparison as c

ROOT = Path(__file__).resolve().parents[1]
D = c.DATA.parent
S = ROOT/'skills/academic-narrative-writing'
OLD = 'dee339acf4682430517bfe7b54fb67865641f215'


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))


def inventory(path, base, paths, read=Path.read_bytes):
    expected = {f.relative_to(base).as_posix():sha256(read(f)).hexdigest() for f in paths}
    entries = [x.split('  ',1) for x in read(path).decode().splitlines()]
    require(len(entries)==len(expected) and {k:v for v,k in entries}==expected, path)


def check_v241(revision):
    def released(path, commit=revision):
        return subprocess.check_output(
            ['git', 'show', commit + ':' + path.relative_to(ROOT).as_posix()], cwd=ROOT)

    H = c.DATA
    P = D/'pilot'
    R = D/'regression'
    # Pin the record index as well as the old package. Replay the working-tree
    # records only after comparing every one of them with that index.
    require((D/'reviewed.sha256').read_bytes() == released(D/'reviewed.sha256'), 'v2.4.1 index')
    inventory(D/'reviewed.sha256', D, [f for f in D.rglob('*')
              if f.is_file() and f != D/'reviewed.sha256'])
    inventory(D/'frozen.sha256', ROOT, [D/'protocol.md', H/'sealed.sha256',
              S/'SHA256SUMS.txt',P/'trial.sha256',P/'to-release.patch.txt'], released)
    payload = subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', revision, '--', S.relative_to(ROOT).as_posix()],
        cwd=ROOT).decode().splitlines()
    require(len(payload) == 25, 'v2.4.1 payload')
    inventory(S/'SHA256SUMS.txt', S, [ROOT/p for p in payload if ROOT/p != S/'SHA256SUMS.txt'], released)
    inventory(H/'sealed.sha256',H,[H/'tasks.json',H/'reader.json'])
    require(tuple(c.load(H/'tasks.json'))==c.IDS, 'six independent tasks')
    for p in [S/'LICENSE', S/'scripts/read_sections.py', *[S/'references'/(f+'.md') for f in
              ['methods-reporting','genre-profiles','composition','reporting-guidelines','whole-manuscript']]]:
        require(released(p, OLD).replace(b'v2.4.0',b'v2.4.1',1)==released(p),p)
    tasks=c.load(P/'tasks.json')
    require(list(tasks)==[f'P{i}' for i in range(1,11)],'pilot')
    for version in ('base','initial'):
        answers=c.load(P/(version+'.json'))
        require(set(answers)==set(tasks) and all(a.strip() for a in answers.values()),version)
    for name in ['writing-prompts','acceptance-cases']:
        f=S/'tests'/(name+'.md')
        require(released(f).startswith(released(f, OLD).replace(b'v2.4.0',b'v2.4.1',1).rstrip()+b'\n'),f)
    lines=released(S/'tests/writing-prompts.md').decode()
    now=dict(re.findall(r'^(\d+)[.] (.*)$',lines,re.M))
    require([now[str(i)] for i in range(116,126)]==list(tasks.values()),'new tasks')
    for a,b in [(1,36),(37,72),(73,96),(97,125)]:
        text=(R/f'{a:02}-{b}.md').read_text()
        ids=re.findall(r'^## (\d+) *$',text,re.M)
        require(ids==list(map(str,range(a,b+1))), (a,b))
        require(all(part.strip() for part in re.split(r'^## \d+ *$',text,flags=re.M)[1:]),ids)
    inventory(R/'initial.sha256',R,[R/'73-96.md'])
    require(re.fullmatch(r'## 96B\s+\S.*',(R/'96B.md').read_text().strip(),re.S),'follow-up')
    table=(R/'decisions.tsv').read_text().splitlines()
    require(table[0]=='id\tdecision\treason',table[0])
    records=[row.split('\t') for row in table[1:]]
    require([i for i,_,_ in records]==list(map(str,range(1,126))), 'review order')
    require(all(d in ('pass','revise') and t.strip() for _,d,t in records),'missing review')
    edits = (R/'edits.md').read_text()
    edited = [i for i,d,_ in records if d=='revise']
    require(edited == re.findall(r'^## (\d+) *$', edits, re.M), 'edits must cover each revision once')
    require(all(section.strip() for section in re.split(r'^## \d+ *$',edits,flags=re.M)[1:]),'empty revision')
    for a,b in [(1,115),(116,125),(1,125)]:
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
