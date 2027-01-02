"""Replay the anonymous v2.6.0 trial and read a locally exported ballot."""
import argparse
import json
from pathlib import Path
import re

from comparison import load
from reader_trial import build
from verify_v260 import assign, IDS, ARMS, LETTERS

DATA = Path(__file__).resolve().parent / 'v2.6.0' / 'held'
SCHEMA = 'reader-reference-v3'


def anonymous(reverse=False):
    by_arm = {k:load(DATA/(k+'.json')) for k in ARMS}
    return {q:{letter:by_arm[arm][q] for letter,arm in
               (reversed(list(mapping.items())) if reverse else mapping.items())}
            for q,mapping in (reversed(list(assign().items())) if reverse else assign().items())}


def rows(rotation=0):
    questions = load(DATA/'reader.json')
    result = []
    codes = LETTERS[rotation:]+LETTERS[:rotation]
    for q, variants in anonymous().items():
        prompt = re.match(r'^[^?？]+[?？]', questions[q])
        if not prompt:
            raise ValueError('missing reader question for '+q)
        result.append(dict(id=q,question=prompt.group(),texts={k:variants[k] for k in codes}))
    return result


FINAL_SCHEMA = 'reader-release-v260'


def final_rows(rotation=0):
    from confirmation260 import masked, QUESTIONS
    questions = [
        "检出的声音少了多少？能否据此判断鸟已经离开？",
        "How can a tracer get through sooner if less water flows out?",
        "表格里的变化有多少可以归给单独延长开放时间？",
        "What can the blue band tell the manufacturer, and how would you check?",
        "怎么选接驳规则？什么条件下会改选？",
        "Why do the bars and individual lines look as though they disagree?",
        "维修活动后，居民有哪些事能自己做了？",
        "Can we establish whether and why the bell fell silent?"
    ]
    drafts = masked()[1]
    letters = ('A','B') if not rotation else ('B','A')
    return [dict(id=q,question=prompt,texts={k:drafts[q][k] for k in letters})
            for q,prompt in zip(QUESTIONS,questions)]


def unpack(export, release=False):
    if release:
        from confirmation260 import masked, QUESTIONS
        ids, letters, schema = QUESTIONS, ('A','B'), FINAL_SCHEMA
        key = masked()[0]
    else:
        ids, letters, schema, key = IDS, LETTERS, SCHEMA, assign()
    if not isinstance(export,dict) or export.get('schema') != schema:
        raise ValueError('wrong export version')
    records = export.get('records')
    if not isinstance(records,list) or len(records) != len(ids):
        raise ValueError('wrong record count')
    ans = []
    orders = [list(letters[i:]+letters[:i]) for i in range(len(letters))]
    try:
        for q,r in zip(ids,records):
            order = r['order']
            if (r['id'] != q or order not in orders or records[0]['order']!=order
                    or r['first_code']!=order[0]):
                raise ValueError('wrong order')
            if r['status'] not in ('unstarted','skipped','in_progress','completed'):
                raise ValueError('bad status')
            if r['status'] != 'completed':
                continue
            if (r['answer_locked'] is not True or not isinstance(r['unclear'],bool)
                    or not isinstance(r['answer'],str) or bool(r['answer'].strip())==r['unclear']):
                raise ValueError('missing or ambiguous answer')
            visits = r['comparison_order']
            if (not isinstance(visits,list) or not visits or visits[0]!=order[1]
                    or list(dict.fromkeys([order[0],*visits]))!=order):
                raise ValueError('missing versions')
            picks = r['preference']['codes']
            if (not isinstance(picks,list) or len(set(picks))!=len(picks)
                    or not set(picks)<=set(letters) or r['preference']['kind']!=
                    ('none' if not picks else 'one' if len(picks)==1 else 'tie')):
                raise ValueError('invalid choice')
            ratings = r['ratings']
            if (not isinstance(ratings,list) or [x['code'] for x in ratings]!=order or
                    any(x['burden'] not in (None,'easy','some','high') for x in ratings)):
                raise ValueError('invalid ratings')
            ans.append(dict(id=q,first=key[q][order[0]],unclear=r['unclear'],
                            preferred=[key[q][k] for k in picks],versions=key[q],
                            burden={key[q][x['code']]:x['burden'] for x in ratings}))
    except (IndexError,TypeError,KeyError) as err:
        raise ValueError('malformed record') from err
    return ans


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--read-export',action='store_true')
    group.add_argument('--rotation',type=int,choices=[0,1,2],default=0)
    parser.add_argument('--release',action='store_true',help='use the final eight pairs')
    opt=parser.parse_args()
    if opt.release and opt.rotation == 2:
        parser.error("two drafts per release question")
    if opt.read_export:
        print(json.dumps(unpack(load(opt.file),opt.release),ensure_ascii=False,indent=2))
    else:
        generate, schema = (final_rows, FINAL_SCHEMA) if opt.release else (rows, SCHEMA)
        page=build(generate(opt.rotation),reference=True,reference_export=(schema,schema+'.json'))
        with opt.file.open('x',encoding='utf-8',newline='\n') as f:
            f.write(page)
