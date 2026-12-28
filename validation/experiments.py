"""Rebuild experimental bundles for the v2.4.0 release."""
from pathlib import Path
import subprocess
from hashlib import sha256
import argparse
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BASE = '963b61345407cab7eb03c74e02a035a0d492fc9a'
NAME = 'academic-narrative-writing'
VERSIONS = ['v2.3.1','v2.3.2','candidate']


def snapshot(tag):
    if tag not in VERSIONS:
        raise ValueError(tag)
    directory = ROOT/'validation/v2.4.0'/tag
    if tag=='candidate':
        checksum = (directory/'SHA256SUMS.txt.txt').read_bytes()
    else:
        checksum = (directory/'files.sha256').read_bytes()
    files = {}
    for row in checksum.decode().splitlines():
        expected,path=row.split('  ',1)
        if path.startswith('/') or '..' in Path(path).parts or path in files:
            raise ValueError(path)
        old = directory/(Path(path).name+'.txt')
        if old.is_file():
            data=old.read_bytes()
        elif tag=='candidate':
            data=subprocess.check_output(['git','show',f'dee339acf4682430517bfe7b54fb67865641f215:skills/{NAME}/{path}'],cwd=ROOT)
        elif path=='README.md':
            data=f'# {tag} 实验副本\n\n只在指定试写中读取，不作正式安装。\n'.encode()
        else:
            data=subprocess.check_output(['git','show',f'{BASE}:skills/{NAME}/{path}'],cwd=ROOT)
            if path.endswith(('.md','.yaml')):
                data=data.replace(b'2.3.0',tag[1:].encode())
        if sha256(data).hexdigest()!=expected:
            raise ValueError(path)
        files[path]=data
    files['SHA256SUMS.txt']=checksum
    return files


def build(tag,out):
    files=snapshot(tag)
    with zipfile.ZipFile(out,'x') as z:
        for f,data in sorted(files.items()):
            info=zipfile.ZipInfo(NAME+'/'+f,(2026,12,27,0,0,0))
            if tag=='candidate':
                info.create_system=3
                info.external_attr=0o100644 << 16
            z.writestr(info,data)
    print(tag,sha256(out.read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('version',choices=VERSIONS)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    build(args.version,args.out)
