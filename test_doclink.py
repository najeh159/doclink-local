from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from doclink import check


class LinkCheckTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()

    def put(self, text, path='README.md'):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding='utf-8')

    def test_relative_percent_encoded_links_from_subdir(self):
        self.put('[ok](../My%20Notes.md?raw=1#part)', 'docs/start.md')
        self.put('# Part', 'My Notes.md')
        self.assertEqual(list(check(self.root)), [])

    def test_reports_missing_reference_link_and_image(self):
        self.put('[manual][id]\n\n![diagram](chart.png)\n\n[id]: manual.md\n')
        self.assertEqual(list(check(self.root)), [
            'README.md:1: missing target: manual.md',
            'README.md:3: missing target: chart.png',
        ])

    def test_ignores_external_anchors_code_and_web_root_paths(self):
        self.put('[web](https://example.com) [anchor](#hello) [root](/a) [cdn](//example.com)\n\n`[code](fake.md)`\n\n```\n[x](no.md)\n```')
        self.put('[ignored](missing)', '.hidden/page.md')
        self.assertEqual(list(check(self.root)), [])

    def test_does_not_follow_targets_outside_root(self):
        self.put('[outside](../out.md)')
        self.assertEqual(list(check(self.root)), ['README.md:1: target leaves scan directory: ../out.md'])

    def test_cli_exit_codes(self):
        cli = Path(__file__).with_name('doclink.py').resolve()
        call = [sys.executable, str(cli), str(self.root)]
        self.put('# A')
        result = subprocess.run(call, capture_output=True, text=True, check=True)
        self.assertIn('No broken local file links', result.stdout)
        self.put('[bad](missing.md)')
        result = subprocess.run(call, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('missing.md', result.stderr)
        result = subprocess.run([*call[:-1], str(self.root / 'missing')], capture_output=True)
        self.assertEqual(result.returncode, 2)
