import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = runpy.run_path(str(ROOT / 'scripts/hlb-readme-tables.py'))


class HarnessCoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counts = TABLES['coverage'](ROOT / 'examples')

    def test_missing_patches_are_distinct_from_failed_attempts(self):
        ripple = self.counts['ripple-65b-preview_default_zcode']
        self.assertEqual(ripple['missing_patch', True], 133)
        self.assertEqual(ripple['missing_patch', False], 182)
        self.assertEqual(ripple['ok', True], 1)
        self.assertEqual(self.counts['glm-5.3-flash_high_opencode']['missing_patch', True], 1)
        self.assertEqual(self.counts['inkling-2-mini_max_mistral-vibe'], {('ok', False): 318})

    def test_readme_coverage_matches_frozen_records(self):
        text = (ROOT / 'examples/hlb-deepswe/README.md').read_text()
        summary = TABLES['coverage_text'](self.counts)
        self.assertIn('<!-- coverage -->\n' + summary + '\n<!-- /coverage -->', text)
        self.assertIn('| Total | 44,520 | 22,630 |', summary)
        self.assertIn('| Missing patch | 318 | 134 |', summary)

    def test_front_page_counts_only_in_scope_successes_as_measured(self):
        rows = TABLES['data']('index.html')['models']
        self.assertEqual({row['agent'] for row in rows}, {'hlb-deepswe_' + name for name in self.counts})
        for row in rows:
            counts = self.counts[row['agent'].removeprefix('hlb-deepswe_')]
            self.assertEqual(row['measured_solved_attempts'], counts['ok', True], row['agent'])
            self.assertEqual(row['upstream_solved_attempts'],
                             sum(n for (_, solved), n in counts.items() if solved), row['agent'])
