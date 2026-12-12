import json
from pathlib import Path
import unittest

from parsimony import merged_diagnostics as merged
from parsimony.scoring import freeze
from tests.test_scoring import record


class MergedDiagnosticsTests(unittest.TestCase):
    def test_language_weights_ties_partial_and_denominator_recovery(self):
        full = {'go': [('one', (1, 2)), ('two', (1, 2))], 'python': [('three', (200, 100))]}
        pairs = {'a': full, 'b': dict(full, python=[('three', (200.1, 100))]),
                 'c': dict(full, python=[('three', (300, 100))]),
                 'partial': {'go': full['go']},
                 'recover': dict(full, python=[('three', (1, 1)), ('bad', (1, -2))])}
        base = merged.evaluate(pairs, 2, 3)
        self.assertEqual(base['a']['ratio'], 1.0)
        self.assertEqual([row['rank'] for row in base.values()], [1, 1, 3, None, None])
        self.assertEqual(base['recover']['comparison_tasks'], 2)
        self.assertEqual(merged.evaluate(pairs, 2, 3, 'bad')['recover']['rank'], 1)
        self.assertIsNone(merged.evaluate(pairs, 2, 2)['partial']['rank'])
        self.assertEqual(merged.leaders(merged.evaluate(pairs, 2, 3, 'one')), [])

    def test_shared_repository_drops_all_attempts_across_languages(self):
        boards = {}
        for lang, shared in [('python', 'org/shared'), ('go', 'Org/Shared')]:
            records = []
            for agent in 'abc':
                for task, repo, net in [('x#1', shared, 1), ('x#2', shared, 3), ('y', shared, 2),
                                        ('z', f'org/{lang}', 2)]:
                    row = record(agent, task, net=net, churn=net)
                    row['provenance']['repo'] = repo
                    row['human_metrics'] = dict(mode='full_file', net_units=4)
                    records.append(row)
            boards[lang] = freeze(records, lang), records
        page = dict(task_count=6, min_rank_tasks=3, ranking_metric=merged.METRIC,
                    models=[dict(agent=a, human_task_net=.5, human_task_net_tasks=6) for a in 'abc'])
        result = merged.diagnose(boards, page)
        self.assertEqual(result['repositories'], 3)
        drop = result['leave_one_repository_out']['org/shared']
        self.assertEqual(drop['tasks'], dict(python=['x', 'y'], go=['x', 'y']))
        self.assertEqual(drop['lost_eligibility'], list('abc'))
        self.assertEqual(result['leader_changes'], 1)
        self.assertEqual(result['models']['a']['unranked_scenarios'], 1)
        page['models'][0]['human_task_net'] = .501
        with self.assertRaisesRegex(ValueError, 'baseline mismatch'):
            merged.diagnose(boards, page)

    def test_provenance(self):
        rows = [record(task='a#1'), record(task='a#2')]
        rows[1]['provenance']['repo'] = 'another/project'
        with self.assertRaisesRegex(ValueError, 'conflicting repositories'):
            merged.repositories(rows)
        rows[0]['provenance'].clear()
        with self.assertRaisesRegex(ValueError, 'missing repository'):
            merged.repositories(rows[:1])

    def test_published_reports(self):
        self.assertEqual(set(merged.board_directories()), {'index', 'swe-milestone'})
        for board in merged.board_directories(Path('go')):
            path = merged.ROOT / 'examples' / 'ranking-diagnostics' / f'merged-{board}.json'
            report = json.loads(path.read_text())
            self.assertEqual(path.with_suffix('.md').read_text(), merged.markdown(board, report))
            html = (merged.ROOT / 'site' / f'{board}.html').read_text()
            page = json.loads(html.split('id="parsimony-data" type="application/json">')[1].split('</script>')[0])
            rows = {a: {k: m[k] for k in ('rank', 'ratio', 'comparison_tasks', 'partial')}
                    for a, m in report['models'].items()}
            merged.verify(page, rows, report['min_rank_tasks'], report['base_tasks'])
            self.assertEqual(report['leaders'], merged.leaders(rows))
            cases = report['leave_one_repository_out']
            self.assertEqual(report['repositories'], len(cases))
            self.assertEqual(report['leader_changes'], sum(c['leaders'] != report['leaders'] for c in cases.values()))
