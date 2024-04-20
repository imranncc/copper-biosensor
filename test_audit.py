import json
from pathlib import Path
import subprocess
import sys
import unittest


class CommandTests(unittest.TestCase):
    def command(self, *args):
        return subprocess.run([sys.executable, '-B', 'audit.py', *args], capture_output=True)

    def test_review(self):
        r = self.command('examples/repeated.csv', '--at', '2', '--claim', '2', '3.4', '0.82988',
                         '--check', 'examples/repeated.svg')
        self.assertEqual(r.returncode, 0, r.stderr)
        report = json.loads(r.stdout)
        self.assertEqual(report['fit']['r2'], '200/241')
        self.assertEqual(report['repeats']['pure_ss'], '10')
        self.assertEqual(report['repeats']['lack_ss'], '32/5')
        self.assertEqual(report['estimate']['mse'], '41/20')
        self.assertEqual(report['holdouts'][2]['max_abs'], '3')
        self.assertTrue(report['figure_checked'] and report['caption_checked'])

    def test_rebuild(self):
        r = self.command('examples/repeated.csv', '--svg')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, Path('examples/repeated.svg').read_bytes())

    def test_errors_leave_stdout_empty(self):
        for args, message in [(('--claim', '2', '3.4', '1.00000'), b'caption mismatch'),
                              (('--at', '4.1'), b'outside'),
                              (('--check', 'examples/repeated.csv'), b'figure differs'),
                              (('--at', ''), b'expected a decimal')]:
            r = self.command('examples/repeated.csv', *args)
            self.assertEqual((r.returncode, r.stdout), (2, b''))
            self.assertIn(message, r.stderr)
        self.assertEqual(self.command('examples/missing.csv').returncode, 2)
