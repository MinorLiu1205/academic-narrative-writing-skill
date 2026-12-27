"""Prepare a first-read trial, or match a private local export to its versions."""
import argparse
from pathlib import Path
import json

from mask_readers import materials, transfer, HERE, read
from reader_trial import build, unique_pairs


def trial(offset=0,candidate=False):
    if not candidate:
        texts,key=transfer()
        prompts=read(HERE/'transfer/reader.json')
        rows=[]
        for q,versions in texts.items():
            names=list(versions)
            names=names[offset:]+names[:offset]
            rows.append(dict(id=q,question=prompts[q]['question'],texts={x:versions[x] for x in names}))
        return rows,key
    rows, key = materials('held', offset)
    table = {row['id']: row for row in rows}
    # Do not repeat the topic of H6 within the same reading session.
    return [table[x] for x in ['H6','H1','H4','H5','H3','H2']], key


def unpack(export):
    rows, key = trial(candidate=any(x["id"]=="H6" for x in export["records"]))
    expected = {r['id'] for r in rows}
    if export['schema'] != 'reader-trial-v1' or len(export['records']) != len(expected):
        raise ValueError('Unexpected form')
    result = []
    for entry in export['records']:
        q = entry['id']
        expected.remove(q)
        codes = entry['order']
        if len(codes) != 3 or set(codes)!=set(key[q]) or entry['first_code']!=codes[0]:
            raise ValueError('Unrecognized item')
        if entry['status'] != 'completed':
            continue
        pref = entry['preference']
        winners = [key[q][x] for x in pref['codes']]
        if pref['kind'] != ('none' if not winners else 'one' if len(winners)==1 else 'tie'):
            raise ValueError('Invalid preference')
        result.append(dict(id=q, first=key[q][codes[0]],
                           uninterrupted=entry['recall_locked'] and not entry['first_read_contaminated'],
                           preference=winners, versions=key[q]))
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file',type=Path)
    p.add_argument('--read-export', action='store_true')
    p.add_argument('--rotation',type=int,choices=[0,1,2],default=0)
    p.add_argument('--candidate',action='store_true')
    a = p.parse_args()
    if a.read_export:
        print(json.dumps(unpack(json.loads(a.file.read_text(encoding='utf-8-sig'),
                                          object_pairs_hook=unique_pairs)), indent=2))
    else:
        page = build(trial(a.rotation,a.candidate)[0])
        with a.file.open('x',encoding='utf-8',newline='\n') as f:
            f.write(page)
