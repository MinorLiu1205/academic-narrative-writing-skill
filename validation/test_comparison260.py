"""Guard selection, movement between topics, anonymous text and local ballot exports."""
import base64
import hashlib
import sys
from pathlib import Path
import unittest

import comparison260 as trial
from verify_v260 import IDS, LETTERS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills/academic-narrative-writing/scripts'))
import route


def ballot():
    return dict(schema=trial.SCHEMA, records=[
        dict(id=q,order=list(LETTERS),first_code='A',status='completed',
             comparison_order=['B','C'],answer_locked=True,answer='understood',
             unclear=False,preference=dict(kind='tie',codes=['B','C']),
             ratings=[dict(code=c,burden=None) for c in LETTERS]) for q in IDS])


class Access(unittest.TestCase):
    def test_crlf_topics(self):
        from unittest.mock import patch
        original = Path.read_bytes
        expected = {t: route.plan([t]) for t in route.RULES}
        with patch.object(Path, 'read_bytes', lambda p: original(p).replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')):
            self.assertEqual(expected, {t: route.plan([t]) for t in route.RULES})

    def test_response_not_peer_review(self):
        a=route.section('genre-profiles','回复审稿人并回查修订稿').strip().encode()
        self.assertEqual(b''.join(p.body for p in route.plan(['revision','response'])).count(a),1)
        for tag in ('translate','review','polish','methods'):
            self.assertNotIn(a,b''.join(p.body for p in route.plan([tag])))

    def test_reasoning_and_figures(self):
        for tag,source,heading in [
            ('argument','narrative-logic','让比较承担推论'),
            ('sources','narrative-logic','让相关研究承担明确的论证任务'),
            ('figures','results-reporting','图中的关系能否成立'),
            ('figures','results-reporting','正文与图表如何分工')]:
            part=route.section(source,heading).strip().encode()
            data=b''.join(p.body for p in route.plan([tag,tag]))
            self.assertEqual(data.count(part),1)
            self.assertNotIn(part,b''.join(p.body for p in route.plan(['methods','polish'])))

    def test_page_and_masks(self):
        for i in range(3):
            rows=trial.rows(i)
            self.assertEqual([r['id'] for r in rows],list(IDS))
            for row in rows:
                self.assertEqual(list(row['texts']),list(LETTERS[i:]+LETTERS[:i]))
                self.assertRegex(row['question'],r'^[^?？]+[?？]$')
            page=trial.build(rows,reference=True,reference_export=(trial.SCHEMA,trial.SCHEMA+'.json'))
            self.assertEqual(page.count('<template id='),30)
            script=page.split('<script>',1)[1].split('</script>',1)[0]
            self.assertIn("script-src 'sha256-"+base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()+"'",page)
            self.assertIn('reader-reference-v3',page)
            self.assertNotIn('v2.6.0',page)
        for k,rev in [('anonymous',False),('reverse',True)]:
            self.assertEqual(trial.load(trial.DATA/(k+'.json')),trial.anonymous(rev))

    def test_ballot_rejects_false_completions(self):
        for change in (dict(answer_locked=False),dict(unclear=True),dict(comparison_order=['C']),
                       dict(order=['B','C','A']),dict(id='Q02'),dict(preference=dict(kind='one',codes=['D']))):
            example=ballot()
            example['records'][0].update(change)
            with self.assertRaises(ValueError):
                trial.unpack(example)

    def test_ballot_keeps_ties_and_skips(self):
        example=ballot()
        example['records'][0]['status']='skipped'
        result=trial.unpack(example)
        self.assertEqual(len(result),9)
        self.assertEqual(result[0]['preferred'],[trial.assign()['Q02'][x] for x in 'BC'])
        self.assertNotIn('understood',str(result))

    def test_release_page_and_exports(self):
        from confirmation260 import masked, QUESTIONS
        for rotation in (0,1):
            items=trial.final_rows(rotation)
            page=trial.build(items,reference=True,reference_export=(trial.FINAL_SCHEMA,trial.FINAL_SCHEMA+'.json'))
            self.assertEqual(page.count('<template id='),16)
            self.assertNotIn('v2.5.0',page)
            self.assertNotIn('v2.6.0',page)
            order=list('BA' if rotation else 'AB')
            export=dict(schema=trial.FINAL_SCHEMA,records=[])
            for q,item in zip(QUESTIONS,items):
                self.assertEqual(list(item['texts']),order)
                export['records'].append(dict(id=q,order=order,first_code=order[0],status='completed',
                    comparison_order=order[1:],answer_locked=True,answer='understood',unclear=False,
                    preference=dict(kind='one',codes=order[:1]),ratings=[dict(code=c,burden=None) for c in order]))
            decoded=trial.unpack(export,release=True)
            self.assertEqual([r['preferred'] for r in decoded],[[masked()[0][q][order[0]]] for q in QUESTIONS])
            with self.assertRaises(ValueError):
                trial.unpack(export)
            export['records'][0]['preference']['codes']=['C']
            with self.assertRaises(ValueError):
                trial.unpack(export,release=True)
