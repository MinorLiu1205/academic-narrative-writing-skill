import unittest
from collections import Counter
from itertools import permutations
from comparison import assign, rows, ARMS, unpack
from reader_trial import build


class ComparisonTests(unittest.TestCase):
    def test_balance(self):
        key = assign()
        for i in range(3):
            data = rows(i)
            visible = [tuple(r['texts']) for r in data]
            named = [tuple(key[r['id']][c] for c in r['texts']) for r in data]
            self.assertEqual(set(visible), set(permutations('ABC')))
            self.assertEqual(set(named), set(permutations(ARMS)))
            for letter in 'ABC':
                self.assertEqual(Counter(d[letter] for d in key.values()),dict.fromkeys(ARMS,2))
            page = build(data,reference=True)
            self.assertEqual(page.count('<template id='),18)
            self.assertNotIn('v2.4.',page)
            self.assertNotIn('answer key',page)

    def test_identify_and_reject_invalid_exports(self):
        for i in range(3):
            records=[]
            for j,r in enumerate(rows(i)):
                codes = list(r['texts'])
                pick = codes[:j%3]
                records.append(dict(id=r['id'],order=codes,first_code=codes[0],
                    comparison_order=codes[1:],status='completed',answer_locked=True,
                    unclear=False,answer='private notes',ratings=[dict(code=c,burden=None) for c in codes],
                    preference=dict(kind=['none','one','tie'][j%3],codes=pick)))
            doc=dict(schema='reader-reference-v1',records=records)
            report=unpack(doc)
            self.assertNotIn('private notes',repr(report))
            self.assertEqual([len(row['preferred']) for row in report],[0,1,2]*2)
            for entry in report:
                self.assertEqual(entry['versions'],assign()[entry['id']])
            for k,v in [('answer_locked',False),('unclear',True),('comparison_order',[]),
                        ('first_code','X'),('preference',dict(kind='tie',codes=['B','B']))]:
                old=records[1][k]
                records[1][k]=v
                with self.assertRaises(ValueError):
                    unpack(doc)
                records[1][k]=old
            records[0]['status']='unstarted'
            self.assertEqual(len(unpack(doc)),5)
            doc['schema']='reader-trial-v1'
            with self.assertRaises(ValueError):
                unpack(doc)
