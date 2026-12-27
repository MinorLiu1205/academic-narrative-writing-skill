import unittest
import re
from collections import Counter
from human import unpack, trial
from mask_readers import matched, read, HERE
from reader_trial import build
from long_input import create


class ReaderTests(unittest.TestCase):
    def test_balance_and_export(self):
        first = {k:set() for k in ['H1','H2','H3','H4','H5','H6']}
        for rotation in range(3):
            rows, key = trial(rotation,True)
            page = build(rows)
            self.assertEqual(page.count('<template id='),18)
            self.assertNotIn('H6b',page)
            records = []
            for row in rows:
                k = row['id']
                codes = list(row['texts'])
                first[k].add(key[k][codes[0]])
                records.append(dict(id=k,order=codes,first_code=codes[0],status='completed',
                                    recall_locked=True,first_read_contaminated=k=='H3',
                                    preference=dict(kind='tie',codes=codes[:2])))
            data = dict(schema='reader-trial-v1', records=records)
            result = unpack(data)
            self.assertEqual(Counter(r['first'] for r in result),dict(free=2,base=2,release=2))
            self.assertEqual(len(result),6)
            for item in result:
                self.assertEqual(item['uninterrupted'],item['id']!='H3')
                self.assertEqual(len(item['preference']),2)
            records[0]['first_code']='?'
            with self.assertRaises(ValueError):
                unpack(data)
        self.assertTrue(all(len(x)==3 for x in first.values()))

    def test_release_form(self):
        first={q:set() for q in ['Q1','Q2','Q3','Q4']}
        for offset in range(3):
            rows,key=trial(offset)
            self.assertEqual(build(rows).count('<template id='),12)
            records=[]
            for row in rows:
                codes=list(row['texts'])
                q=row['id']
                first[q].add(key[q][codes[0]])
                records.append(dict(id=q,order=codes,first_code=codes[0],status='completed',
                                    recall_locked=True,first_read_contaminated=False,
                                    preference=dict(kind='none',codes=[])))
            self.assertEqual(len(unpack(dict(schema='reader-trial-v1',records=records))),4)
        self.assertTrue(all(len(x)==3 for x in first.values()))

    def test_match(self):
        folder=HERE/'held'
        pairs,key=matched()
        self.assertEqual(pairs,read(folder/'pairs.json'))
        self.assertEqual(key,read(folder/'pair-key.json'))
        self.assertEqual(len(pairs),7)
        self.assertEqual(set(key),set(read(folder/'editor.json')))
        self.assertEqual(set(key),set(read(folder/'paired.json')))
        for q,d in read(folder/'paired.json').items():
            self.assertTrue(all(k in pairs[q] for k in d['pick']))
            self.assertTrue(d['note'].strip())

    def test_long_aggregate(self):
        rows=re.findall(r'站号 (\d+)。([南北]岸)。A (\d+) 条。B (\d+) → (\d+) 条。C (\d+) → (\d+) 条。',create())
        self.assertEqual([int(r[0]) for r in rows],list(range(1,241)))
        root=HERE/'regression'
        for d, change in [('long.md',0),('long-late.md',3)]:
            draft=(root/d).read_text()
            self.assertIn('在海湾通勤线上，早班候车时间影响旅客能否赶上第一班渡轮。',draft)
            for region in ('北岸','南岸','合计'):
                sub=[list(map(int,r[2:])) for r in rows if region in ('合计',r[1])]
                n,a,b,c,e=map(sum,zip(*sub))
                b+=change*(len(sub) if region=='北岸' else 160 if region=='合计' else 0)
                line=next(x for x in draft.splitlines() if x.startswith('| '+region))
                self.assertIn(f'{n:,}',line)
                for v in (a,b,c,e):
                    self.assertIn(f'{v:,}（{100*v/n:.2f}%）',line)
                delta=100*(a-b-c+e)/n
                self.assertIn(f'{delta:+.2f}'.replace('-','−'),line)
