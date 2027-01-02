"""Fetch selected, complete sections from the installed bundle. No writes or external calls."""
from pathlib import Path
import argparse
import re
import sys

if __package__:
    from . import read_sections as reader
else:
    import read_sections as reader

# Named sections deliberately fail closed if an editor moves a heading.
RULES = {
    'translate': [('genre-profiles','先确定可以改什么')],
    'polish': [('genre-profiles','先确定可以改什么')],
    'review': [('genre-profiles','先确定可以改什么')],
    'revision': [('genre-profiles','先确定可以改什么')],
    'argument': [('narrative-logic','让比较承担推论')],
    'response': [('genre-profiles','先确定可以改什么'),('genre-profiles','回复审稿人并回查修订稿')],
    'abstract': [('narrative-logic','摘要和引言各自回答什么')],
    'intro': [('narrative-logic','引言让读者看见研究为什么值得做')],
    'sources': [('narrative-logic','让相关研究承担明确的论证任务'),('narrative-logic','多项证据能把问题回答到哪一步')],
    'methods': [('methods-reporting','段落先写操作'),('methods-reporting','确定解释深度'),
                ('methods-reporting','从一个输出倒查实施条件'),('methods-reporting','顺着研究经过写清谁作了什么判断')],
    'replication': [('methods-reporting','从一个输出倒查实施条件')],
    'roles': [('methods-reporting','顺着研究经过写清谁作了什么判断')],
    'meaning': [('narrative-logic','讨论要解释结果改变了什么')],
    'design': [('methods-reporting','按研究设计选择容易漏掉的条件')],
    'development': [('methods-reporting','方法开发与研发记录'),('methods-reporting','相同事实在各节承担的任务')],
    'results': [('results-reporting','先决定整组结果值得写什么'),('results-reporting','从结果材料到段落')],
    'headings': [('results-reporting','让小标题与段首共同交代发现'),('results-reporting','给首句减负'),('narrative-logic','逐句判断关系')],
    'comparison': [('results-reporting','多个比较怎样读得清'),('results-reporting','从统计结果回到所测对象'),('narrative-logic','逐句判断关系')],
    'exception': [('results-reporting','异常发生在哪里，改变了什么判断')],
    'stages': [('results-reporting','不同证据能说多远'),('results-reporting','多阶段研究怎样承接')],
    'figures': [('results-reporting','图中的关系能否成立'),('results-reporting','正文与图表如何分工')],
    'discussion': [('narrative-logic','讨论要解释结果改变了什么'),('narrative-logic','多项证据能把问题回答到哪一步')],
    'synthesis': [('narrative-logic','多项证据能把问题回答到哪一步')],
    'flow': [('narrative-logic','逐句判断关系'),('narrative-logic','从一段读到下一段')],
    'whole': [('whole-manuscript',None)],
    'audit': [('revision-checklist','对主要判断作双向核验'),('revision-checklist','逐句联读')],
    'results-check': [('revision-checklist','结果六问')],
    'final': [('revision-checklist','按内容复读'),('revision-checklist','对每处免责或限定问两次'),('revision-checklist','交付')],
}


def section(name, title):
    path = reader.references().get(name)
    if not path:
        raise ValueError('missing reference: '+name)
    text = path.read_bytes().decode('utf-8').replace('\r\n', '\n')
    if title is None:
        return text
    parts = re.split(r'(?m)(?=^## )', text)
    found = [part for part in parts if part.startswith('## '+title+'\n')]
    if len(found)!=1 or not found[0].split('\n',1)[1].strip():
        raise ValueError('missing, duplicate or empty: '+title)
    return found[0]


def plan(tags):
    chosen = {}
    for tag in tags:
        if tag not in RULES:
            raise ValueError('unknown topic: '+tag)
        for name,title in RULES[tag]:
            chosen[(name,title)] = None
    text = b''
    for name,title in chosen:
        body = section(name,title)
        text += ('['+name+']\n'+body.rstrip()+'\n\n').encode()
    return reader.paginate(text)


def main():
    cli = argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    cli.add_argument('topics', nargs='*')
    cli.add_argument('--page', type=int,default=1)
    cli.add_argument('--list', action='store_true')
    opts = cli.parse_args()
    if opts.list:
        if opts.topics:
            cli.error('--list takes no topics')
        for tag,parts in RULES.items():
            print(tag,' / '.join(t or n for n,t in parts))
        return
    if not opts.topics:
        cli.error('select topics using --list')
    try:
        pages = plan(opts.topics)
    except (OSError,ValueError) as exc:
        cli.error(str(exc))
    i=opts.page
    if i<1 or i>len(pages):
        cli.error('page out of range')
    label=' '.join(dict.fromkeys(opts.topics))
    end='END '+label if i==len(pages) else f'NEXT {label} --page {i+1}'
    sys.stdout.buffer.write(f'[{label} | {i}/{len(pages)}]\n'.encode()+pages[i-1].body+f'[{end}]\n'.encode())


if __name__=='__main__':
    main()
