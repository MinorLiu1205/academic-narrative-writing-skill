#!/usr/bin/env python3
"""Build a self-contained Chinese reading trial (Python 3.9+, standard library).

    python3 -B validation/reader_trial.py input.json output.html
    python3 -B validation/reader_trial.py --reference input.json reference.html

Input is a nonempty array of {"id":"H1","question":"…","texts":{"X9":"…","K7":"…"}}.
Supply anonymous codes and balanced order upstream. The first entry in each
texts object is read first. Only distribute material approved for the reader:
the file contains all texts and questions, and blinding is at the UI level.
Use a separate copy/session for each reader. No data survive a refresh.

Export v1 uses visible milliseconds, not verified attention. Compare order records
displayed versions, not whether someone read them. For uninterrupted first recall,
check recall_locked and first_read_contaminated. Ratings can be left unmarked.

build(rows, reference=True) shows the question and first text together until
the answer is locked. reader-reference-v1 measures prompted understanding,
not recall. reference_ms includes both reading and answering. Each draft's
optional transition and inference notes are collected only after locking.
"""

import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import re


def unique_pairs(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("JSON 中存在重复字段或稿件代码。")
        result[name] = value
    return result


def validate(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("输入须为非空 JSON 数组。")
    seen = set()
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != {"id", "question", "texts"}:
            raise ValueError(f"第 {i} 题只应包括 id、question 和 texts。")
        texts = row["texts"]
        if not isinstance(texts, dict) or len(texts) < 2:
            raise ValueError(f"第 {i} 题至少需要两个匿名版本。")
        for item in (row["id"], row["question"], *texts.keys(), *texts.values()):
            if not isinstance(item, str) or not item.strip() or "\0" in item:
                raise ValueError(f"第 {i} 题的标识、问题、稿件代码和正文都须为非空字符串。")
            item.encode("utf-8")
        if row["id"] in seen:
            raise ValueError(f"第 {i} 题的 id 重复。")
        seen.add(row["id"])


# Only emit fixed tags. Raw HTML, image syntax and links remain inert text.
INLINE = re.compile(r"(`[^`\n]+`|\*\*[^*\n]+\*\*|(?<!\*)\*[^*\n]+\*(?!\*))")
BLOCK = re.compile(r"^(#{1,6}|>|[-*+]|\d+[.)])\s+(.+)$")


def inline(text):
    def wrap(match):
        token = match[0]
        n, tag = (2, "strong") if token.startswith("**") else (1, "code" if token[0] == "`" else "em")
        return f"<{tag}>{token[n:-n]}</{tag}>"

    return INLINE.sub(wrap, html.escape(text))


def cells(line):
    return [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line.strip("|"))]


def markdown(text):
    """Small Markdown subset for prose, simple lists and rectangular pipe tables."""
    lines = [s.strip() for s in text.splitlines()] + ["", ""]
    out, paragraph = [], []

    def flush():
        if paragraph:
            out.append("<p>" + inline("\n".join(paragraph)) + "</p>")
            paragraph.clear()

    i = 0
    while i < len(lines) - 1:
        line, following = lines[i:i + 2]
        i += 1
        if not line:
            flush()
            continue
        if "|" in line and "|" in following:
            headers, separators = cells(line), cells(following)
            if (len(headers) == len(separators) >= 2 and
                    all(re.fullmatch(r":?-{2,}:?", s) for s in separators)):
                flush()
                out.append('<div class="table" tabindex="0"><table><thead><tr>')
                out.extend(f'<th scope="col">{inline(c)}</th>' for c in headers)
                out.append("</tr></thead><tbody>")
                i += 1
                while "|" in lines[i] and len(cells(lines[i])) == len(headers):
                    out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(lines[i])) + "</tr>")
                    i += 1
                out.append("</tbody></table></div>")
                continue
        match = BLOCK.match(line)
        if not match:
            paragraph.append(line)
            continue
        flush()
        mark, content = match.groups()
        if mark[0] in "#>":
            tag = "blockquote" if mark == ">" else f"h{len(mark)}"
            out.append(f"<{tag}>{inline(content)}</{tag}>")
        else:
            tag = "ol" if mark[0].isdigit() else "ul"
            start = f' start="{mark[:-1]}"' if tag == "ol" else ""
            out.append(f"<{tag}{start}><li>{inline(content)}</li>")
            while (next_item := BLOCK.match(lines[i])):
                m, content = next_item.groups()
                if m[0] in "#>" or m[0].isdigit() != (tag == "ol"):
                    break
                out.append(f"<li>{inline(content)}</li>")
                i += 1
            out.append(f"</{tag}>")
    return "".join(out)


RECALL_INTRO = """<h1>按平时的习惯阅读</h1>
<p>每题先读一篇。点「读完了」后，原文会收起。请凭记忆回答一个问题，然后比较几份写法。</p>"""
REFERENCE_INTRO = """<h1>带着问题读稿</h1>
<p>每题先看一稿。写下你的理解，或选「说不清」。回答时可以随时查阅原文。</p>
<p>锁定回答后，再比较几稿。可以并列，也可以选「都不用」。</p>"""
RECALL_HINT = "点代号切换已展示的稿件。先前读过的内容可能让后面的稿子更容易理解。"
REFERENCE_HINT = "点代号可切换已展示的稿件，包含第一稿。每稿下方都可单独批注。"

RECALL_RESPONSE = """<section id="memory" class="sheet" hidden>
<h1 id="question"></h1>
<label>凭记忆写下你的判断<textarea rows="6" id="answer" autocomplete="off" spellcheck="false"></textarea></label>"""
REFERENCE_RESPONSE = """<div id="annotation" hidden></div>
<section id="response" class="sheet" hidden>
<label>写下你的理解<textarea rows="4" id="answer" aria-describedby="question" autocomplete="off" spellcheck="false"></textarea></label>"""

PAGE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'sha256-@HASH@'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>阅读记录</title>
<style>
*{box-sizing:border-box}
:root{--ink:#203431;--green:#125e52;--line:#d6dfda;--muted:#536962;--paper:#fffefa}
body{margin:0;background:#f5f5ef;color:var(--ink);font:16px/1.7 system-ui,"PingFang SC",sans-serif;overflow-wrap:anywhere}
[hidden]{display:none!important}
main,header,footer{max-width:49rem;margin:auto;padding:1rem clamp(.9rem,4vw,2rem)}
header,footer,.row{display:flex;align-items:center;gap:.65rem;flex-wrap:wrap}
header,footer{background:#f5f5ef}
header{border-bottom:1px solid var(--line)}
footer{position:sticky;bottom:0;border-top:1px solid var(--line);padding-bottom:max(.8rem,env(safe-area-inset-bottom))}
main{min-height:63vh}
#bar{margin-right:auto;font-weight:650}
#tabs{position:sticky;top:0;display:flex;gap:.5rem;overflow:auto;padding:.6rem 0;background:#f5f5ef}
#tabs button{white-space:nowrap;flex:none}
#tabs button[aria-pressed=true]{color:white;background:var(--green)}
button,input,textarea,select{font:inherit;color:inherit;accent-color:var(--green)}
button,select{background:var(--paper);border:1px solid #b7c9c2;border-radius:.65rem;padding:.5rem .9rem;min-height:44px;cursor:pointer}
button:hover{border-color:var(--green);box-shadow:0 1px 4px #123c341c}
button:disabled{opacity:.55;cursor:default}
.primary{background:var(--green);color:white;border-color:var(--green);font-weight:600}
#next{margin-left:auto}
:focus-visible{outline:3px solid #af6b1c;outline-offset:3px}
main:focus,article:focus{outline:none}
h1,h2,h3,h4,h5,h6{line-height:1.45;margin:1em 0 .55em}
h1{font-size:1.55rem}h2{font-size:1.3rem}
p{margin:.9em 0}
small,.hint{font-size:.92rem;color:var(--muted)}
article,fieldset,.sheet{background:var(--paper);border-radius:1rem;border:1px solid var(--line);padding:clamp(1rem,4vw,2rem);margin:1rem 0;min-width:0}
article{font:clamp(1.08rem,2.4vw,1.2rem)/1.95 Georgia,"Songti SC","Noto Serif CJK SC",serif}
article>:first-child,.sheet>:first-child{margin-top:0}
article>:last-child,.sheet>:last-child{margin-bottom:0}
blockquote{margin:1em 0;padding-left:1em;border-left:3px solid #91b5a8}
.table{overflow:auto}
table{border-collapse:collapse;min-width:100%;font: .92em/1.65 system-ui,sans-serif}
th,td{border-bottom:1px solid var(--line);padding:.55em;text-align:left;min-width:5em}
th{background:#edf3ef}
label{display:block;margin:.6em 0}
textarea{display:block;resize:vertical;width:100%;background:white;border:1px solid #9bb6ab;border-radius:.55rem;padding:.7rem;margin-top:.3rem}
input[type=checkbox]{width:1.2rem;height:1.2rem;vertical-align:middle;margin-right:.45rem}
legend{font-weight:bold;color:var(--green)}
summary{cursor:pointer;color:var(--green)}
#list button{display:block;width:100%;text-align:left;margin:.5rem 0}
@media(max-width:480px){button{padding:.45rem .7rem}header,footer{gap:.45rem}#bar{width:100%}main{padding-top:.4rem}}
</style>
</head>
<body>
<header><span id="bar" aria-live="polite">阅读记录</span>
<button id="overview" hidden>题目列表</button><button id="download" hidden>导出记录</button></header>
<main tabindex="-1" id="main">
<noscript>需要启用 JavaScript 才能进行本地阅读。</noscript>
<section id="intro" class="sheet">
@INTRO@
<p>可以跳过，稍后从题目列表返回。没有时间限制。</p>
<p class="hint">记录只留在本页，包含回答、操作顺序和页面可见时长。请勿填写身份信息。刷新或关闭前，请导出记录。</p>
<button id="start" class="primary">开始阅读</button>
</section>
<section id="index" hidden><h1 id="summary"></h1><div id="list"></div>
<p class="hint">导出文件包含所有题目的当前进度。下载后请按约定交还文件。</p>
<button class="primary" id="save">导出 JSON 记录</button></section>
<section id="task" hidden>
@QUESTION@<div id="compare" hidden>
<p class="hint">@HINT@</p>
</div>
<nav id="tabs" aria-label="切换稿件" hidden></nav>
<article id="paper" tabindex="-1" hidden></article>
@RESPONSE@
<label><input type="checkbox" id="unclear" autocomplete="off">说不清</label>
<p class="hint" id="notice"></p>
</section>
<section id="rating" hidden>
<h1>你最愿意采用哪一稿？</h1>
<p>并列可多选。下面的阅读感受和修改意见可以留空。</p>
<div class="row" id="choices"></div>
<div id="notes"></div>
</section>
</section>
</main>
<footer id="actions" hidden>
<button id="skip">跳过</button><button id="back" hidden>回看原文</button>
<button id="next" class="primary">@NEXT@</button></footer>
@DATA@
<script>@SCRIPT@</script>
</body></html>
"""


COMPARISON = """  } else if (r.phase==='compare') {
    r.phase='rating';
  } else {
    if (!r.preference) return '请选择稿件，或选择「都不用」。';
    r.status='completed';
  }
}
"""

MODEL = """
'use strict';
const schema='reader-trial-v1', filename='reader-trial.json';
const progress={read:'阅读',recall:'回忆',compare:'比较',rating:'评价'};
function newRecord(item) {
  return {
    id:item.id, order:item.codes, first_code:item.codes[0], phase:'read',
    status:'unstarted', ever_skipped:false, question_seen:false,
    interrupted_before_recall:false, reread_after_question:false, first_read_contaminated:false,
    recall:'', unclear:false, recall_locked:false, comparison_order:[],
    preference:null, ratings:item.codes.map(code=>({
      code, burden:null, reread:'', rewrite:'', comparison_ms:0
    })),
    first_read_ms:0, reread_ms:0, recall_ms:0, rating_ms:0
  };
}
function interrupt(r) {
  if (!r.recall_locked) r.interrupted_before_recall = r.first_read_contaminated = true;
}
function reread(r) {
  r.phase='read';
  r.reread_after_question=r.first_read_contaminated=true;
}
function measure(r, idx, ms) {
  if (r.phase==='read') r[r.question_seen?'reread_ms':'first_read_ms']+=ms;
  else if (r.phase==='compare') r.ratings[idx].comparison_ms+=ms;
  else r[r.phase+'_ms']+=ms;
}
function advance(r) {
  if (r.phase==='read') {
    r.phase='recall';
    r.question_seen=true;
  } else if (r.phase==='recall') {
    if (!r.recall.trim() && !r.unclear) return '请写下判断，或选择「说不清」。';
    r.recall_locked=true;
    r.phase='compare';
""" + COMPARISON

REFERENCE_TEMPLATE = """
'use strict';
const schema='@SCHEMA@', filename='@FILENAME@';
const progress={reference:'带题查阅',compare:'比较',rating:'评价'};
function newRecord(item) {
  return {
    id:item.id, order:item.codes, first_code:item.codes[0], phase:'reference',
    status:'unstarted', ever_skipped:false, answer:'', unclear:false, answer_locked:false,
    comparison_order:[], preference:null, ratings:item.codes.map(code=>({
      code, burden:null, reread:'', rewrite:'', transition:'', inference:'', comparison_ms:0
    })),
    reference_ms:0, rating_ms:0
  };
}
function measure(r,idx,ms) {
  if (r.phase==='compare') r.ratings[idx].comparison_ms+=ms;
  else r[r.phase+'_ms']+=ms;
}
function advance(r) {
  if (r.phase==='reference') {
    if (!r.answer.trim() && !r.unclear) return '请写下你的理解，或选择「说不清」。';
    if (r.unclear) r.answer='';
    r.answer_locked=true;
    r.phase='compare';
""" + COMPARISON


def reference_model(schema, filename):
    if not re.fullmatch(r"[a-z0-9-]+", schema) or not re.fullmatch(r"[a-z0-9-]+\.json", filename):
        raise ValueError("Invalid reference export identifiers")
    return REFERENCE_TEMPLATE.replace("@SCHEMA@", schema).replace("@FILENAME@", filename)


REFERENCE_MODEL = reference_model("reader-reference-v1", "reader-reference.json")

RECALL_UI = """
function present(r) {
  $('memory').hidden=r.phase!=='recall';
  if (r.phase==='read') {
    $('paper').hidden=false;
    $('paper').append($('t'+pos+'-0').content.cloneNode(true));
    $('next').textContent='读完了';
  } else if (r.phase==='recall') {
    $('question').textContent=items[pos].question;
    $('answer').value=r.recall;
    $('unclear').checked=r.unclear;
    $('notice').textContent=(r.reread_after_question?'已记录回看。':'回看原文会留下标记。')+'进入比较后，回答将锁定。';
    $('back').hidden=false;
    $('back').textContent='回看原文';
    $('next').textContent='保存并比较';
  }
}
function tabName(code,i) { return code+(i===0?' · 首读':''); }
function annotate(group,note) {
  commentFields(group,note,[['reread','需要回读的位置'],['rewrite','必须重写的位置']]);
}
$('answer').oninput=()=>current.recall=$('answer').value;
$('unclear').onchange=()=>current.unclear=$('unclear').checked;
function back(r) {
  if (r.phase==='recall') reread(r);
  else r.phase='compare';
}
"""

REFERENCE_UI = """
// Keep a draft while the reader tries "unclear". Only the selected response is exported.
const drafts=items.map(()=>'');
function showResponse(r) {
  $('answer').value=drafts[pos];
  $('answer').disabled=$('unclear').checked=r.unclear;
  $('notice').textContent=r.unclear?'将只记录「说不清」。取消勾选可继续作答。':'可对照上文作答。进入比较后，回答将锁定。';
}
function present(r) {
  $('question').textContent=items[pos].question;
  $('annotation').replaceChildren();
  $('annotation').hidden=r.phase!=='compare';
  $('response').hidden=r.phase!=='reference';
  if (r.phase==='reference') {
    $('paper').hidden=false;
    $('paper').append($('t'+pos+'-0').content.cloneNode(true));
    showResponse(r);
    $('next').textContent='锁定并比较';
  } else {
    drafts[pos]=$('answer').value='';
    if (r.phase==='compare') annotate($('annotation'),r.ratings[version]);
  }
}
function tabName(code) { return code; }
function annotate(parent,note) {
  const details=document.createElement('details'), summary=document.createElement('summary');
  summary.textContent='批注稿 '+note.code+'（可选）';
  details.className='sheet';
  details.append(summary);
  commentFields(details,note,[['transition','转折处（可摘录原句或标明位置）'],
    ['inference','自己补出的推理（如有）'],['reread','回读的位置'],['rewrite','想改写的地方']]);
  parent.append(details);
}
$('answer').oninput=()=>{
  if (current && !current.answer_locked && !current.unclear) {
    drafts[pos]=current.answer=$('answer').value;
  }
};
$('unclear').onchange=()=>{
  if (!current || current.answer_locked) return;
  current.unclear=$('unclear').checked;
  current.answer=current.unclear?'':drafts[pos];
  showResponse(current);
};
function back(r) { if (r.phase==='rating') r.phase='compare'; }
function interrupt() {} // Returning to the question is part of this task.
"""


SHARED_UI = """
const $ = id=>document.getElementById(id);
const items=JSON.parse($('data').textContent);
const records=items.map(newRecord);
let pos=-1, current=null, version=0, since=null;
const lastVersion=items.map(()=>1);
function clock() {
  const now=Math.round(performance.now());
  if (current && since!==null) measure(current,version,now-since);
  since=current && !document.hidden ? now : null;
}
document.addEventListener('visibilitychange',clock);
function topOfPage() {
  $('main').focus({preventScroll:true});
  window.scrollTo(0,0);
}
function button(name, fn) {
  const b=document.createElement('button');
  b.textContent=name;
  b.onclick=fn;
  return b;
}
function label(parent, text, control) {
  const l=document.createElement('label');
  l.append(text,control);
  parent.append(l);
}
function commentFields(parent,note,fields) {
  for (const [key,name] of fields) {
    const t=document.createElement('textarea');
    t.rows=2;
    t.autocomplete='off';
    t.spellcheck=false;
    t.value=note[key];
    t.oninput=()=>note[key]=t.value;
    label(parent,name,t);
  }
}
function rating(r) {
  const choices=$('choices'), notes=$('notes');
  choices.replaceChildren();
  notes.replaceChildren();
  const boxes=[...r.order,'都不用'].map((code,i)=>{
    const box=document.createElement('input'), none=i===r.order.length;
    box.type='checkbox';
    box.autocomplete='off';
    box.checked=!!r.preference && (none?r.preference.kind==='none':r.preference.codes.includes(code));
    const l=document.createElement('label');
    l.append(box,none?code:'稿 '+code);
    choices.append(l);
    box.onchange=()=>{
      if (box.checked) boxes.forEach((other,j)=>{
        if (none ? j<i : j===r.order.length) other.checked=false;
      });
      const codes=r.order.filter((_,j)=>boxes[j].checked);
      const kind=boxes[r.order.length].checked?'none':codes.length>1?'tie':codes.length?'one':null;
      r.preference=kind?{kind,codes}:null;
      if (!kind && r.status==='completed') {
        r.status='in_progress';
        $('skip').hidden=false;
        $('next').textContent='完成评价';
      }
    };
    return box;
  });
  for (const note of r.ratings) {
    const group=document.createElement('fieldset'), title=document.createElement('legend');
    title.textContent='稿 '+note.code;
    group.append(title);
    const select=document.createElement('select');
    for (const [name,value] of [['未标注',''],['顺畅','easy'],['有些费力','some'],['很费力','high']])
      select.add(new Option(name,value));
    select.value=note.burden||'';
    select.onchange=()=>note.burden=select.value||null;
    label(group,'阅读负担　',select);
    annotate(group,note);
    notes.append(group);
  }
}
function nextUnseen(r) {
  return r.order.findIndex((code,i)=>i>0 && !r.comparison_order.includes(code));
}
function showVersion(i) {
  clock();
  lastVersion[pos]=i;
  display();
}
function display() {
  const r=current, phase=r.phase, compare=phase==='compare';
  if (compare) {
    version=lastVersion[pos];
    r.comparison_order.push(r.order[version]);
  }
  $('bar').textContent='第 '+(pos+1)+' / '+items.length+' 题 · '+progress[phase];
  $('index').hidden=$('intro').hidden=true;
  $('overview').hidden=$('download').hidden=$('task').hidden=$('actions').hidden=false;
  $('rating').hidden=phase!=='rating';
  $('compare').hidden=$('tabs').hidden=$('paper').hidden=!compare;
  $('back').hidden=phase!=='rating';
  $('back').textContent='返回比较';
  $('skip').hidden=r.status==='completed';
  $('tabs').replaceChildren();
  $('paper').replaceChildren();
  present(r);
  if (compare) {
    $('paper').append($('t'+pos+'-'+version).content.cloneNode(true));
    r.order.forEach((code,i)=>{
      const tab=button(tabName(code,i),()=>showVersion(i));
      tab.setAttribute('aria-pressed',String(i===version));
      tab.disabled=i>0 && !r.comparison_order.includes(code);
      $('tabs').append(tab);
      if (i===version) tab.scrollIntoView({block:'nearest',inline:'nearest'});
    });
    $('next').textContent=nextUnseen(r)<0?'填写评价':'看下一稿';
  } else if (phase==='rating') {
    rating(r);
    $('next').textContent=r.status==='completed'?'返回列表':pos+1===items.length?'完成并查看进度':'完成并继续';
  }
  topOfPage();
  since=document.hidden?null:Math.round(performance.now());
}
function openItem(i) {
  clock();
  pos=i;
  current=records[i];
  if (current.status!=='completed') current.status='in_progress';
  display();
}
function overview() {
  clock();
  if (current) interrupt(current);
  current=null;
  since=null;
  $('task').hidden=$('actions').hidden=$('overview').hidden=true;
  $('index').hidden=false;
  $('bar').textContent='阅读记录';
  $('summary').textContent='已完成 '+records.filter(r=>r.status==='completed').length+' / '+items.length+' 题';
  const names={unstarted:'未开始',skipped:'已跳过',in_progress:'继续',completed:'已完成 · 查看评价'};
  $('list').replaceChildren(...records.map((r,i)=>button('第 '+(i+1)+' 题　'+names[r.status],()=>openItem(i))));
  topOfPage();
}
function onward() {
  if (pos+1===items.length || records[pos+1].status==='completed') overview();
  else openItem(pos+1);
}
$('overview').onclick=overview;
$('start').onclick=()=>openItem(0);
$('back').onclick=()=>{
  clock();
  back(current);
  display();
};
$('skip').onclick=()=>{
  current.ever_skipped=true;
  current.status='skipped';
  interrupt(current);
  onward();
};
$('next').onclick=()=>{
  clock();
  const r=current, before=r.phase;
  if (before==='compare' && nextUnseen(r)>=0) return showVersion(nextUnseen(r));
  const completed=r.status==='completed';
  const error=advance(r);
  if (error) return window.alert(error);
  if (before==='rating') return completed?overview():onward();
  display();
};
$('download').onclick=$('save').onclick=()=>{
  clock();
  const data=JSON.stringify({schema,records},null,2);
  const url=URL.createObjectURL(new Blob([data],{type:'application/json;charset=utf-8'}));
  const a=document.createElement('a');
  a.href=url;
  a.download=filename;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),30000);
};
$('start').textContent='开始阅读 · 共 '+items.length+' 题';
"""

SCRIPT = MODEL + SHARED_UI + RECALL_UI
REFERENCE_SCRIPT = REFERENCE_MODEL + SHARED_UI + REFERENCE_UI


def build(rows, *, reference=False, reference_export=None):
    validate(rows)
    payload, templates = [], []
    for i, row in enumerate(rows):
        payload.append({"id": row["id"], "question": row["question"], "codes": list(row["texts"])})
        for j, text in enumerate(row["texts"].values()):
            templates.append(f'<template id="t{i}-{j}">{markdown(text)}</template>')
    data = json.dumps(payload, ensure_ascii=True).replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    content = f'<script type="application/json" id="data">{data}</script>\n' + "\n".join(templates)
    script = REFERENCE_SCRIPT if reference else SCRIPT
    if reference_export is not None:
        if not reference:
            raise ValueError("Custom export identifiers require a reference trial")
        script = reference_model(*reference_export) + SHARED_UI + REFERENCE_UI
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    return (PAGE.replace("@INTRO@", REFERENCE_INTRO if reference else RECALL_INTRO)
            .replace("@HINT@", REFERENCE_HINT if reference else RECALL_HINT)
            .replace("@QUESTION@", '<h1 id="question"></h1>\n' if reference else '')
            .replace("@RESPONSE@", REFERENCE_RESPONSE if reference else RECALL_RESPONSE)
            .replace("@NEXT@", "锁定并比较" if reference else "读完了")
            .replace("@HASH@", digest).replace("@SCRIPT@", script).replace("@DATA@", content))


def main():
    parser = argparse.ArgumentParser(description="将已匿名、已排好顺序的 JSON 题目制成离线阅读页。")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--reference", action="store_true", help="带题查阅原文，先锁定回答再比较。")
    args = parser.parse_args()
    try:
        rows = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_pairs)
        page = build(rows, reference=args.reference)
        with args.output.open("x", encoding="utf-8", newline="\n") as output:
            output.write(page)
    except FileExistsError:
        parser.error("输出文件已存在，请指定新文件名。")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
