import base64
from collections import Counter
import hashlib
from itertools import permutations
import unittest
from unittest.mock import patch

import comparison
import comparison250 as trial
import reader_trial


class AssignmentTests(unittest.TestCase):
    def test_balance(self):
        key = trial.assign()
        self.assertEqual(key, comparison.assign(250030))
        self.assertEqual(list(key), [f'H{i}' for i in range(1, 7)])
        self.assertEqual({tuple(d) for d in key.values()}, set(permutations('ABC')))
        self.assertEqual({tuple(d.values()) for d in key.values()}, set(permutations(trial.ARMS)))
        for letter in 'ABC':
            self.assertEqual(Counter(d[letter] for d in key.values()), dict.fromkeys(trial.ARMS, 2))

    def test_historical_defaults(self):
        self.assertEqual(comparison.assign(), comparison.assign(241028))
        self.assertNotEqual(comparison.assign(), trial.assign())
        self.assertEqual(hashlib.sha256(reader_trial.REFERENCE_SCRIPT.encode()).hexdigest(),
                         '01fc8990bcf90e544ef78f67e24d0e585318d30aca975ae5725c96ab31a5ad5f')


class PageTests(unittest.TestCase):
    def test_rotations_and_anonymous_exports(self):
        key = trial.assign()
        for i in range(3):
            data = trial.rows(i)
            self.assertEqual([r['id'] for r in data], list(trial.IDS))
            for r in data:
                order = list(key[r['id']])
                self.assertEqual(list(r['texts']), order[i:] + order[:i])
            page = trial.build(data)
            self.assertEqual(page.count('<template id='), 18)
            self.assertIn("schema='reader-reference-v2', filename='reader-reference-v2.json'", page)
            for excluded in ('reader-reference-v1', 'reader-reference.json', 'v2.5.', 'answer key'):
                self.assertNotIn(excluded, page)
            script = page.split('<script>', 1)[1].split('</script>', 1)[0]
            digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
            self.assertIn(f"script-src 'sha256-{digest}'", page)
        backward = trial.anonymous(reverse=True)
        for q, texts in trial.anonymous().items():
            self.assertEqual(list(backward[q].items()), list(reversed(list(texts.items()))))


def synthetic_material(path):
    if path.parent != trial.DATA:
        raise AssertionError('unexpected material directory')
    if path.name == 'reader.json':
        return {q: {'question': 'Question'} for q in trial.IDS}
    if path.stem not in trial.ARMS or path.suffix != '.json':
        raise AssertionError('unexpected material file')
    return {q: f'{path.stem} {q}' for q in trial.IDS}


def synthetic_export(rotation=0):
    records = []
    for i, r in enumerate(trial.rows(rotation)):
        codes = list(r['texts'])
        pick = codes[:i % 4]
        records.append(dict(id=r['id'], order=codes, first_code=codes[0], status='completed',
                            comparison_order=[codes[1], *codes], answer_locked=True,
                            answer='' if i == 0 else 'private answer', unclear=i == 0,
                            ratings=[dict(code=c, burden=b, rewrite='private note')
                                     for c, b in zip(codes, (None, 'some', 'high'))],
                            preference=dict(kind=['none', 'one', 'tie', 'tie'][i % 4], codes=pick)))
    return dict(schema='reader-reference-v2', records=records)


class ExportTests(unittest.TestCase):
    def setUp(self):
        material = patch.object(comparison, 'load', side_effect=synthetic_material)
        material.start()
        self.addCleanup(material.stop)

    def test_decode(self):
        for i in range(3):
            doc = synthetic_export(i)
            result = trial.unpack(doc)
            self.assertEqual(len(result), 6)
            self.assertNotIn('private', repr(result))
            for r, decoded in zip(doc['records'], result):
                key = trial.assign()[r['id']]
                self.assertEqual(decoded, dict(
                    id=r['id'], first=key[r['first_code']], unclear=r['unclear'], versions=key,
                    preferred=[key[c] for c in r['preference']['codes']],
                    burden={key[s['code']]: s['burden'] for s in r['ratings']}))
            for r, status in zip(doc['records'], ('unstarted', 'in_progress', 'skipped')):
                r['status'] = status
            self.assertEqual([r['id'] for r in trial.unpack(doc)], ['H4', 'H5', 'H6'])

    def test_reject_mixed_trials(self):
        doc = synthetic_export()
        with self.assertRaises(ValueError):
            comparison.unpack(doc)
        for schema in ('reader-reference-v1', 'reader-trial-v1', None):
            with self.assertRaises(ValueError):
                trial.unpack(dict(doc, schema=schema))
        doc['records'][1] = synthetic_export(1)['records'][1]
        with self.assertRaises(ValueError):
            trial.unpack(doc)

    def test_reject_malformed_records(self):
        for k, v in [('status', 'other'), ('id', 'H1'), ('first_code', 'X'),
                     ('answer_locked', 1), ('answer', ' '), ('answer', None), ('unclear', True),
                     ('comparison_order', []), ('comparison_order', 'ABC'), ('order', None),
                     ('ratings', []), ('ratings', [{'code': 'A', 'burden': 'other'}]),
                     ('preference', None), ('preference', dict(kind='one', codes=['X'])),
                     ('preference', dict(kind='tie', codes=['B', 'B'])),
                     ('preference', dict(kind='one', codes=[]))]:
            with self.subTest(field=k, value=v):
                doc = synthetic_export()
                doc['records'][1][k] = v
                with self.assertRaises(ValueError):
                    trial.unpack(doc)


if __name__ == '__main__':
    unittest.main()
