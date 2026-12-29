"""Check section selection and paging from a different working directory."""
import sys
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / 'skills/academic-narrative-writing/scripts'
sys.path.insert(0,str(DIR))
import route


def cli(*params):
    return subprocess.run([sys.executable, '-B', str(DIR/'route.py'), *params],cwd=ROOT,capture_output=True)


class Routes(unittest.TestCase):
    def test_all_topics(self):
        for name, pairs in route.RULES.items():
            expected = []
            for source, title in pairs:
                text = (DIR.parent / 'references' / (source+'.md')).read_text()
                if title:
                    text = text[text.index('## '+title+'\n'):].split('\n## ',1)[0]
                expected.append('['+source+']\n'+text.rstrip()+'\n\n')
            pages = route.plan([name])
            self.assertEqual(b''.join(p.body for p in pages),''.join(expected).encode())

    def test_overlapping_topics_and_end(self):
        tags = ['translate','polish','revision','headings','results','comparison','audit','results-check']
        pages = route.plan(tags)
        self.assertEqual(pages,route.plan(tags[2:]))
        self.assertGreater(len(pages),1)
        for n,p in enumerate(pages,1):
            r = cli(*tags,'--page',str(n))
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertLessEqual(len(p.body),6500)
            expected = 'NEXT '+' '.join(tags)+' --page '+str(n+1) if n < len(pages) else 'END '+' '.join(tags)
            self.assertTrue(r.stdout.endswith(p.body+('['+expected+']\n').encode()))
            self.assertNotIn('判据中的示例',r.stdout.decode())
        self.assertIn('接续已有文字',pages[0].body.decode())

    def test_implicit_links_keep_the_entire_section_once(self):
        for task,topic in [('comparison','逐句判断关系'),('headings','逐句判断关系'),
                           ('sources','多项证据能把问题回答到哪一步'),('discussion','多项证据能把问题回答到哪一步')]:
            section = route.section('narrative-logic',topic).strip().encode()
            only = b''.join(p.body for p in route.plan([task]))
            mixed = b''.join(p.body for p in route.plan([task,'flow','synthesis']))
            self.assertIn(section, only)
            self.assertEqual(mixed.count(section),1)
            self.assertNotIn(section,b''.join(p.body for p in route.plan(['methods','translate'])))

    def test_readers_can_find_new_checks_without_duplicate_sections(self):
        for main, tag, source, title in (
            ('methods', 'replication', 'methods-reporting', '从一个输出倒查实施条件'),
            ('methods', 'roles', 'methods-reporting', '顺着研究经过写清谁作了什么判断'),
            ('discussion', 'meaning', 'narrative-logic', '讨论要解释结果改变了什么'),
        ):
            part = route.section(source, title).strip().encode()
            for tags in ([main], [tag], [main, tag], [tag, main]):
                body = b''.join(p.body for p in route.plan(tags))
                self.assertEqual(body.count(part), 1)
        body = b''.join(p.body for p in route.plan(['revision']))
        self.assertIn('叙事底稿'.encode(), body)
        self.assertNotIn('复现条件'.encode(), body)

    def test_no_untrusted_inputs(self):
        for args in [(), ('../SKILL.md',),('audit','../tests'),('intro','--page','0'),('intro','--page','99')]:
            r=cli(*args)
            self.assertEqual(r.returncode,2)
            self.assertFalse(r.stdout)
        self.assertEqual(cli('--list').returncode,0)
        with self.assertRaises(ValueError):
            route.section('missing',None)
        with self.assertRaises(ValueError):
            route.section('genre-profiles','not present')
        with patch.object(Path,'read_bytes',return_value=b'## A\nx\n## A\ny\n'):
            with self.assertRaises(ValueError):
                route.section('genre-profiles','A')


if __name__=='__main__':
    unittest.main()
