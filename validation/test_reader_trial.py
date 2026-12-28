"""Run with python3 -B -m unittest discover -s validation -p test_reader_trial.py.

The generator and all Python tests need only the standard library. If Node is
installed, also exercise the embedded script against a small DOM test double.
No browser, network, input datasets or personal responses are used.
"""

import base64
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import reader_trial as trial


ROWS = [{"id": "H1", "question": "问题甲", "texts": {"88": "A", "12": "B", "05": "C"}},
        {"id": "H2", "question": "问题乙", "texts": {"K7": "D", "X9": "E"}}]
REFERENCE_ROWS = [{"id": f"S{i}", "question": f"第{i}场演出在哪天？",
                   "texts": {"88": "演出定在周五。", "12": "周五开演。", "05": "演出日为周五。"}}
                  for i in range(1, 7)]


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def payload(page):
    return json.loads(re.search(r'id="data">(.*?)</script>', page, re.S)[1])


class TrialTests(unittest.TestCase):
    def test_cli_and_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "input.json"
            output = Path(temp) / "output.html"
            source.write_text(json.dumps(ROWS), encoding="utf-8-sig")
            cmd = [sys.executable, "-B", trial.__file__, str(source), str(output)]
            subprocess.run(cmd, check=True)
            self.assertEqual(output.read_text(encoding="utf-8"), trial.build(ROWS))
            output.write_bytes(b"keep me")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(output.read_bytes(), b"keep me")
            other = Path(temp) / "reference.html"
            subprocess.run([*cmd[:-1], str(other), "--reference"], check=True)
            self.assertEqual(other.read_text(encoding="utf-8"), trial.build(ROWS, reference=True))

    def test_validation(self):
        for bad in (None, [], [None], [{**ROWS[0], "key": "secret"}], [ROWS[1]] * 2,
                    [{**ROWS[0], "texts": {"K7": "a"}}], [{**ROWS[0], "question": "  "}],
                    [{**ROWS[0], "id": 5}], [{**ROWS[0], "texts": {"K7": 3, "Z1": "b"}}]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                trial.build(bad)
        with self.assertRaises(ValueError):
            json.loads('{"K7":"a","K7":"b"}', object_pairs_hook=trial.unique_pairs)

    def test_blind_order(self):
        page = trial.build(ROWS)
        self.assertEqual([p["codes"] for p in payload(page)], [["88", "12", "05"], ["K7", "X9"]])
        self.assertEqual(payload(page)[0]["question"], "问题甲")
        self.assertIn('<h1 id="question"></h1>', page)
        self.assertIn('<template id="t0-0"><p>A</p></template>', page)
        self.assertNotIn("问题甲", page.split('<script type="application/json"')[0])
        self.assertNotIn("localStorage", page)
        self.assertNotIn("sessionStorage", page)

    def test_inert_strings_and_csp(self):
        for reference in (False, True):
            with self.subTest(reference=reference):
                self.check_inert_strings_and_csp(reference)

    def check_inert_strings_and_csp(self, reference):
        attack = '</template></script><img src=x onerror="bad()"><script>bad()</script>\u2028&@HASH@'
        rows = [{"id": attack, "question": attack, "texts": {attack: attack, "2": "**" + attack + "**"}}]
        page = trial.build(rows, reference=reference)
        tags = Tags()
        tags.feed(page)
        self.assertEqual(sum(tag == "script" for tag, _ in tags.tags), 2)
        self.assertFalse(any(tag in {"img", "iframe", "a", "link", "object"} or
                             any(k.startswith("on") or k in {"href", "src"} for k in attrs)
                             for tag, attrs in tags.tags))
        self.assertEqual(payload(page)[0]["codes"][0], attack)
        self.assertIn("default-src 'none'", page)
        script = re.search(r"<script>(.*?)</script>", page, re.S)[1]
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.assertIn("script-src 'sha256-" + digest + "'", page)

    def test_reference_page(self):
        page = trial.build(REFERENCE_ROWS, reference=True)
        self.assertEqual(page.count('<template id='), 18)
        self.assertEqual(len(payload(page)), 6)
        self.assertIn("reader-reference-v1", page)
        self.assertLess(page.index('id="question"'), page.index('id="paper"'))
        self.assertLess(page.index('id="paper"'), page.index('id="answer"'))
        for term in ("凭记忆", "recall", "reader-trial-v1", "first_read_contaminated",
                     "sessionStorage", "localStorage", "fetch("):
            self.assertNotIn(term, page)
        tags = Tags()
        tags.feed(page)
        ids = [a["id"] for t, a in tags.tags if "id" in a]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(set(re.findall(r"\$\('([a-z]+)'\)", page)) - set(ids))

    def test_markdown(self):
        rendered = trial.markdown("# 段落\n\n**要点**与`变量`\n\n- 甲\n- 乙\n\n"
                                  "| A | B |\n|---|:---:|\n|a\\|b|<img>|\n\n末段")
        for mark in ("<h1>段落</h1>", "<strong>要点</strong>", "<code>变量</code>",
                     "<ul><li>甲</li><li>乙</li></ul>", "<td>a|b</td>", "&lt;img&gt;", "<p>末段</p>"):
            self.assertIn(mark, rendered)
        self.assertEqual(trial.markdown("甲" * 100000).count("甲"), 100000)

    @unittest.skipUnless(shutil.which("node"), "Optional JavaScript runtime unavailable")
    def test_offline_interaction(self):
        test = DOM + "\ndocument.getElementById('data').textContent=" + json.dumps(json.dumps(payload(trial.build(ROWS))))
        test += ";\n" + trial.SCRIPT + INTERACTION
        subprocess.run(["node", "-"], input=test, text=True, check=True)

    @unittest.skipUnless(shutil.which("node"), "Optional JavaScript runtime unavailable")
    def test_reference_interaction(self):
        page = trial.build(REFERENCE_ROWS, reference=True)
        script = re.search(r"<script>(.*?)</script>", page, re.S)[1]
        test = DOM + "\ndocument.getElementById('data').textContent=" + json.dumps(json.dumps(payload(page)))
        test += ";\n" + script + REFERENCE_INTERACTION
        subprocess.run(["node", "-"], input=test, text=True, check=True)


DOM = """
const assert=require('node:assert/strict');
let now=0, lastAlert='', result;
class Element {
  constructor(id) {
    this.id=id;
    this.children=[];
    this.content={cloneNode:()=>id};
    this.attrs={};
  }
  setAttribute(k,v){ this.attrs[k]=v; }
  append(...nodes){ this.children.push(...nodes); }
  replaceChildren(...nodes){ this.children=nodes; }
  add(node){ this.append(node); }
  focus(){}
  scrollIntoView(){}
  click(){ if(this.onclick)this.onclick(); }
  remove(){}
}
const els=new Map(), events={};
const document={
  hidden:false,
  body:new Element('body'),
  getElementById(id){ if(!els.has(id))els.set(id,new Element(id));return els.get(id); },
  createElement(tag){ return new Element(tag); },
  addEventListener(name,fn){ events[name]=fn; }
};
const performance={now:()=>now};
const window={scrollTo(){},alert(msg){lastAlert=msg;}};
const Option=class {};
const URL={createObjectURL(blob){result=blob;return 'blob:local';}};
const setTimeout=()=>{};
"""


INTERACTION = """
const click=id=>$(id).click();
click('start');
assert.equal($('memory').hidden,true);
assert.deepEqual($('paper').children,['t0-0']);
now=135;document.hidden=true;events.visibilitychange();
now=835;document.hidden=false;events.visibilitychange();
now=850;click('next');
assert.equal($('question').textContent,'问题甲');
assert.equal($('paper').children.length,0);
assert.equal(current.first_read_ms,150);
click('next');
assert.ok(lastAlert && !current.recall_locked);
now=900;click('back');
now=975;click('next');
assert.equal(current.reread_ms,75);
assert.equal(current.reread_after_question,true);
assert.equal(current.first_read_contaminated,true);
$('answer').value='记得甲';$('answer').oninput();
now=1000;click('next');
assert.equal(current.recall_locked,true);
assert.equal(current.recall_ms,75);
assert.deepEqual($('paper').children,['t0-1']);
assert.equal($('tabs').children[2].disabled,true);
now=1040;click('next');
assert.deepEqual($('paper').children,['t0-2']);
$('tabs').children[0].click();
now=1070;click('next');
assert.deepEqual(current.comparison_order,['12','05','88']);
assert.equal(current.ratings[1].comparison_ms,40);
assert.equal(current.ratings[0].comparison_ms,30);
const choose=i=>{
  const box=$('choices').children[i].children[0];
  box.checked=true;box.onchange();
};
choose(0);choose(2);
assert.deepEqual(current.preference,{kind:'tie',codes:['88','05']});
const field=$('notes').children[1].children[2].children[1];
field.value='第二段';field.oninput();
click('back');click('next');
assert.equal(current.ratings[1].reread,'第二段');
click('next');
assert.equal(current.id,'H2');
click('skip');
assert.equal(records[1].status,'skipped');
$('list').children[1].click();
assert.equal(current.interrupted_before_recall,true);
click('next');
$('unclear').checked=true;$('unclear').onchange();
click('next');click('next');
choose(0);choose(2);
assert.deepEqual(current.preference,{kind:'none',codes:[]});
click('next');click('save');
result.text().then(raw=>{
  const output=JSON.parse(raw);
  assert.equal(output.schema,'reader-trial-v1');
  assert.equal(output.records[0].recall,'记得甲');
  assert.equal(output.records[1].unclear,true);
  assert.ok(output.records.every(r=>r.status==='completed'));
  assert.ok(output.records.every(r=>!('texts' in r) && !('question' in r)));
  assert.equal(output.records[0].first_code,'88');
  $('list').children[1].click();
  const none=$('choices').children[2].children[0];
  none.checked=false;none.onchange();
  assert.equal(current.status,'in_progress');
  assert.equal(current.preference,null);
  choose(1);
  assert.deepEqual(current.preference,{kind:'one',codes:['X9']});
});
const clean=newRecord(items[1]);
advance(clean);clean.unclear=true;advance(clean);interrupt(clean);
assert.equal(clean.first_read_contaminated,false);
"""


REFERENCE_INTERACTION = """
const click=id=>$(id).click();
const write=(field,text)=>{ field.value=text;field.oninput(); };
const check=(box,value=true)=>{ box.checked=value;box.onchange(); };
const selectDraft=i=>check($('choices').children[i].children[0]);
const field=i=>$('annotation').children[0].children[i+1].children[1];
async function run() {
  click('start');
  assert.equal($('question').textContent,'第1场演出在哪天？');
  assert.equal($('response').hidden,false);
  assert.equal($('paper').hidden,false);
  assert.equal($('tabs').hidden,true);
  assert.equal($('annotation').hidden,true);
  assert.equal($('rating').hidden,true);
  write($('answer'),'  ');
  click('next');
  assert.ok(lastAlert && !current.answer_locked);
  assert.deepEqual($('paper').children,['t0-0']);
  write($('answer'),'周五');
  check($('unclear'));
  click('overview');click('save');
  const partial=JSON.parse(await result.text());
  assert.equal(partial.schema,'reader-reference-v1');
  assert.equal(partial.records.length,6);
  assert.equal(partial.records[0].answer,'');
  assert.equal(partial.records[0].answer_locked,false);
  assert.equal(partial.records[0].unclear,true);
  assert.equal(partial.records[1].status,'unstarted');
  $('list').children[0].click();
  assert.equal($('answer').disabled,true);
  check($('unclear'),false);
  assert.equal($('answer').value,'周五');
  now=100;document.hidden=true;events.visibilitychange();
  now=200;document.hidden=false;events.visibilitychange();
  now=250;click('next');
  assert.equal(current.reference_ms,150);
  assert.equal(current.answer_locked,true);
  assert.equal($('response').hidden,true);
  assert.equal($('annotation').hidden,false);
  assert.deepEqual($('paper').children,['t0-1']);
  assert.deepEqual($('tabs').children.map(b=>b.textContent),['88','12','05']);
  assert.equal($('tabs').children[2].disabled,true);
  write($('answer'),'锁定后不应改变');check($('unclear'));
  assert.equal(current.answer,'周五');
  assert.equal(current.unclear,false);
  write(field(0),'第一句');
  now=290;$('tabs').children[0].click();
  assert.deepEqual($('paper').children,['t0-0']);
  assert.equal(field(0).value,'');
  write(field(1),'日期指本周');
  now=300;click('next');
  assert.deepEqual($('paper').children,['t0-2']);
  click('next');
  assert.equal(current.preference,null);
  assert.equal($('notes').children[1].children[2].children[1].children[1].value,'第一句');
  selectDraft(0);selectDraft(2);
  click('back');$('tabs').children[0].click();
  assert.equal(field(1).value,'日期指本周');
  click('overview');$('list').children[0].click();
  assert.equal(current.phase,'compare');
  assert.equal($('response').hidden,true);
  click('next');click('next');
  click('skip');
  for (let i=2;i<6;i++) {
    assert.equal(current.phase,'reference');
    assert.equal($('question').textContent,'第'+(i+1)+'场演出在哪天？');
    assert.deepEqual($('paper').children,['t'+i+'-0']);
    assert.equal($('answer').value,'');
    write($('answer'),'待确认');
    check($('unclear'));
    click('next');click('next');click('next');
    selectDraft(3);click('next');
  }
  $('list').children[1].click();
  assert.equal(current.ever_skipped,true);
  assert.equal($('answer').disabled,false);
  write($('answer'),'星期五');
  click('next');click('next');click('next');selectDraft(1);click('next');
  click('save');
  assert.equal(document.body.children.at(-1).download,'reader-reference.json');
  const output=JSON.parse(await result.text());
  assert.equal(output.schema,'reader-reference-v1');
  assert.ok(output.records.every(r=>r.status==='completed' && r.answer_locked));
  assert.ok(output.records.every(r=>!!r.answer.trim()!==r.unclear));
  assert.ok(output.records.every(r=>!('question' in r) && !('texts' in r) && !('recall' in r)));
  const first=output.records[0];
  assert.deepEqual(first.preference,{kind:'tie',codes:['88','05']});
  assert.equal(first.answer,'周五');
  assert.equal(first.ratings[0].inference,'日期指本周');
  assert.equal(first.ratings[1].transition,'第一句');
  assert.equal(first.ratings[1].comparison_ms,40);
  assert.equal(first.ratings[0].comparison_ms,10);
  assert.deepEqual(output.records[2].preference,{kind:'none',codes:[]});
  assert.equal(output.records[2].answer,'');
}
run().catch(e=>{console.error(e);process.exitCode=1;});
"""


if __name__ == "__main__":
    unittest.main()
