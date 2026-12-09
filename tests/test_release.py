import json
import tempfile
import unittest
from pathlib import Path

from parsimony.release import audit, freeze_dataset
from parsimony import storage


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dataset = Path(self.tmp.name) / 'data.jsonl'
        self.dataset.write_text(json.dumps({'instance_id': 'a', 'repo': 'org/repo',
                                            'base_commit': 'abc', 'patch': ''}) + '\n')
        self.panel = freeze_dataset(self.dataset, 'beta-test', analyzer_commit='a' * 40)
        self.record = dict(agent='model', task_id='a', python_version=self.panel['python_version'],
                           analyzer_version='0.1.0', published_resolved_count=1,
                           benchmark_tasks=1, resolve_rate=1.0, resolved=True,
                           analysis_status='ok', metrics={'mode': 'full_file', 'excluded_files': ['README.md']},
                           provenance={'repo': 'org/repo', 'base_commit': 'abc'})

    def test_coverage_and_exclusions(self):
        result = audit(self.panel, [self.record], self.dataset)
        row = result['agents'][0]
        self.assertEqual((row['successful_analyses'], row['missing_records']), (1, 0))
        self.assertEqual(row['excluded_files'], ['README.md'])
        missing = audit(self.panel, [{**self.record, 'analysis_status': 'error', 'metrics': None}])
        self.assertEqual(missing['agents'][0]['resolved_missing_analysis'], 1)

    def test_rejects_wrong_dataset_and_duplicate_records(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            audit(self.panel, [self.record, self.record])
        self.dataset.write_text(storage.read_text(self.dataset) + '\n')
        with self.assertRaisesRegex(ValueError, 'checksum'):
            audit(self.panel, [self.record], self.dataset)

    def test_rejects_wrong_base_and_resolve_count(self):
        with self.assertRaisesRegex(ValueError, 'base commit'):
            audit(self.panel, [{**self.record, 'provenance': {'repo': 'org/repo', 'base_commit': 'wrong'}}])
        with self.assertRaisesRegex(ValueError, 'totals disagree'):
            audit(self.panel, [{**self.record, 'resolved': False}])

    def test_analyzer_commit_enforced_when_recorded(self):
        with self.assertRaisesRegex(ValueError, 'analyzer commit'):
            audit(self.panel, [{**self.record, 'analyzer_commit': 'b' * 40}])
        row = audit(self.panel, [{**self.record, 'analyzer_commit': 'a' * 40}])['agents'][0]
        self.assertEqual(row['unverified_analyzer_commit_records'], 0)
        self.assertEqual(audit(self.panel, [self.record])['agents'][0]['unverified_analyzer_commit_records'], 1)

    def test_out_of_scope_and_value_only_counts(self):
        hidden = {**self.record, 'metrics': {'mode': 'full_file', 'churn': 0, 'structural_churn': 0,
                                             'touched_files': ['setup.py'], 'excluded_files': ['setup.py']}}
        row = audit(self.panel, [hidden])['agents'][0]
        self.assertEqual((row['out_of_scope_successes'], row['zero_normalized_edit_records']), (1, 1))
        renamed = {**self.record, 'metrics': {'mode': 'full_file', 'churn': 2, 'structural_churn': 0,
                                              'touched_files': ['a.py'], 'excluded_files': []}}
        self.assertEqual(audit(self.panel, [renamed])['agents'][0]['value_only_edit_records'], 1)

    def test_rejects_invalid_totals_and_truthy_outcomes(self):
        for update in ({'published_resolved_count': True}, {'published_resolved_count': -1},
                       {'benchmark_tasks': True}, {'benchmark_tasks': 0},
                       {'resolve_rate': True}, {'resolve_rate': float('nan')},
                       {'resolve_rate': float('inf')}, {'resolved': 'false'}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                audit(self.panel, [{**self.record, **update}])

    def test_partial_records_must_be_compatible_with_published_total(self):
        panel = {**self.panel, 'task_count': 2,
                 'tasks': {**self.panel['tasks'], 'b': self.panel['tasks']['a']}}
        row = {**self.record, 'benchmark_tasks': 2, 'resolve_rate': 0.5}
        self.assertEqual(audit(panel, [row])['agents'][0]['missing_records'], 1)
        with self.assertRaisesRegex(ValueError, 'totals disagree'):
            audit(panel, [{**row, 'published_resolved_count': 0, 'resolve_rate': 0}])
        with self.assertRaisesRegex(ValueError, 'totals disagree'):
            audit(panel, [{**row, 'resolved': False, 'published_resolved_count': 2, 'resolve_rate': 1}])

    def test_dataset_population_is_unique(self):
        self.dataset.write_text(storage.read_text(self.dataset) * 2)
        with self.assertRaisesRegex(ValueError, 'unique'):
            freeze_dataset(self.dataset, 'bad', analyzer_commit='a' * 40)


if __name__ == '__main__':
    unittest.main()
