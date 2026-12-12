import json
from pathlib import Path
import unittest

from parsimony.metric_robustness import compare, language_pairs, markdown, pair_support, ranks
from tests.test_scoring import record


def sample(agent, task, value, human=2):
    row = record(agent, task, value, value)
    row['metrics'].update(net_tokens=value, complexity_delta=value)
    row['human_metrics'] = dict(record(net=human, churn=human)['metrics'], net_tokens=human, complexity_delta=human)
    return row


class MetricTests(unittest.TestCase):
    def test_site_baseline_matches_verified_repository_reports(self):
        root = Path(__file__).resolve().parents[1] / 'examples/ranking-diagnostics'
        for board in ('index', 'models', 'swe-milestone'):
            report = json.loads((root / f'metric-{board}.json').read_text())
            merged = json.loads((root / f'merged-{board}.json').read_text())
            self.assertEqual(report['inputs'], merged['inputs'])
            self.assertEqual(report['models'].keys(), merged['models'].keys())
            for agent, row in report['models'].items():
                base = merged['models'][agent]
                self.assertEqual((row['site_net'], row['site_tasks'], row['site_rank']),
                                 (base['ratio'], base['comparison_tasks'], base['rank']))
            self.assertEqual((root / f'metric-{board}.md').read_text(), markdown(report))

    def test_pool_attempts_then_weight_language_ratios_by_task_count(self):
        failed = sample('a', 't#3', 98)
        failed['resolved'] = False
        go = language_pairs([sample('a', 't#1', 4), sample('a', 't#2', 8), failed])
        py = language_pairs([sample('a', 't', 10, 10), sample('a', 'u', 10, 10), sample('b', 't', 5, 10)])
        report = compare({'go': go, 'python': py}, 1)
        self.assertEqual(report['baseline_changes'], [])
        self.assertEqual(report['models']['a']['ratios']['net_units'], 1.667)
        self.assertFalse(report['models']['b']['ranked'])
        self.assertIsNone(report['metrics']['net_tokens']['spearman'])

    def test_missing_attempt_drops_whole_task_and_nonpositive_total_drops_language(self):
        missing = sample('a', 't#1', 2)
        del missing['metrics']['net_tokens']
        zero = sample('a', 'u', 6)
        zero['human_metrics']['complexity_delta'] = 0
        go = language_pairs([missing, sample('a', 't#2', 8), zero])
        report = compare({'go': go, 'python': language_pairs([sample('a', 'v', 2)])}, 2)
        model = report['models']['a']
        self.assertEqual(model['missing_scalars'], 1)
        self.assertEqual(model['nonpositive'], {'go': ['complexity_delta']})
        self.assertEqual(model['site_tasks'], 3)
        self.assertEqual(model['tasks'], {'python': 1})
        self.assertEqual(set(model['ratios'].values()), {1})
        self.assertEqual(report['baseline_changes'], ['a'])
        self.assertFalse(model['ranked'])
        self.assertIn('complexity_delta', markdown(dict(report, board='test')))

    def test_midranks_and_top_ties(self):
        rows = [sample(a, 't', n) for a, n in zip('abcd', [2, 4, 6, 6])]
        for row, n in zip(rows, [6, 6, 4, 2]):
            row['metrics']['net_tokens'] = n
        report = compare({'go': language_pairs(rows)}, 1)
        self.assertEqual(ranks({'a': 1, 'b': 1, 'c': 2}), {'a': 1, 'b': 1, 'c': 3})
        self.assertEqual(report['metrics']['net_tokens']['spearman'], -0.888889)
        self.assertEqual(report['metrics']['net_tokens']['left'], [])
        self.assertEqual(len(report['metrics']['net_units']['top_three']), 4)

    def test_conflicting_reference_rejected(self):
        with self.assertRaisesRegex(ValueError, 'conflicting human'):
            language_pairs([sample('a', 't', 2), sample('b', 't', 3, 5)])

    def test_pairwise_comparison_restores_tasks_lost_only_to_complexity(self):
        rows = [sample('a', 't', 2), sample('b', 't', 4)]
        for row in rows:
            row['human_metrics']['complexity_delta'] = 0
        shared = language_pairs(rows)
        self.assertEqual(compare({'go': shared}, 1)['ranked'], 0)
        pairs = pair_support(rows, shared, 'churn')
        report = compare({'go': pairs}, 1, ('net_units', 'churn'))
        self.assertEqual(report['ranked'], 2)
        self.assertEqual(report['metrics']['churn']['spearman'], 1)
