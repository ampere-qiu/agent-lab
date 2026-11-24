"""Protect the staged Week 6 construction steps and solution-free download."""
from pathlib import Path
from zipfile import ZipFile
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class Week06ContentTests(unittest.TestCase):
    def test_download_matches_reviewed_starter_without_solutions(self):
        with ZipFile(ROOT / 'docs/downloads/week06-starter.zip') as archive:
            names = archive.namelist()
            self.assertEqual(len(names), 8)
            for name in names:
                relative = Path(name).relative_to('week06-exercises')
                self.assertNotIn(relative.name, ('hello_graph.py', 'email_graph.py', 'document_graph.py', '.env'))
                self.assertFalse(relative.name.startswith('my_'))
                self.assertEqual(archive.read(name), (ROOT / 'week06-starter' / relative).read_bytes())

    def test_lesson_has_four_construction_blocks_before_modification(self):
        for language in ('docs', 'docs-ja'):
            text = (ROOT / language / 'week-6-first-graph.md').read_text()
            construction = text.split('{ #modify }')[0]
            blocks = re.findall(r'^```python[^\n]*\n(.*?)^```', construction, re.M | re.S)
            self.assertEqual(len(blocks), 4)
            self.assertIn('class GreetingState', blocks[0])
            self.assertIn('def greet', blocks[1])
            self.assertIn('def build_graph', blocks[2])
            self.assertIn('def main', blocks[3])

    def test_new_lessons_are_incremental_and_compile(self):
        for language in ('docs', 'docs-ja'):
            for page, filename, count in (
                ('week-6-email-graph.md', 'my_email_graph.py', 5),
                ('week-6-tool-agent.md', 'my_document_graph.py', 6),
            ):
                text = (ROOT / language / page).read_text()
                blocks = re.findall(r'^```python title="' + re.escape(filename) + r' — block \d+ of \d+"\n(.*?)^```', text, re.M | re.S)
                self.assertEqual(len(blocks), count)
                compile('\n'.join(blocks), filename, 'exec')

    def test_learning_plan_links_to_released_lessons(self):
        for language in ('docs', 'docs-ja'):
            text = (ROOT / language / 'week-6-learning-plan.md').read_text()
            self.assertNotIn('Coming next', text)
            self.assertNotIn('次回公開', text)
            self.assertIn('(week-6-email-graph.md)', text)
            self.assertIn('(week-6-tool-agent.md)', text)

    def test_student_pages_do_not_require_unshipped_reference_programs(self):
        for language in ('docs', 'docs-ja'):
            for page in (ROOT / language).glob('week-6-*.md'):
                with self.subTest(language=language, page=page.name):
                    text = page.read_text()
                    self.assertNotRegex(text, r'\bpython (?:hello|email|document)_graph\.py')
                    self.assertNotRegex(text.lower(), r'instructor|starter.only|教員|完成プロジェクト')
