import copy
import unittest

from parsimony.scoring import freeze, indexed_percentile, percentile, score_records, task_score


def record(agent='a', task='task', net=10, churn=10, resolved=True):
    return dict(agent=agent, task_id=task, resolved=resolved, analysis_status='ok',
                analyzer_version='0.1', python_version='3.14', resolve_rate=0.5,
                published_result_categories=['resolved' if resolved else 'unresolved'],
                provenance=dict(repo='org/repo', base_commit='abc'),
                metrics=dict(mode='full_file', net_units=net, churn=churn,
                             units_added=(churn + net) // 2, units_deleted=(churn - net) // 2))


def track(language='go', parser='parser-1'):
    return dict(language=language, unit_version='tree-sitter-units-v1',
                versions={'parser': parser})


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.panel = freeze([record('a', net=5, churn=9), record('b'),
                             record('c', net=10, churn=30)], 'test-panel')

    def test_indexed_percentile_matches_linear_scan_with_ties(self):
        for refs in [[0], [-4, 0, 0, 2, 4], [3] * 100]:
            for value in range(-5, 6):
                self.assertEqual(indexed_percentile(value, refs), percentile(value, refs))

    def test_iterators_match_lists(self):
        rows = [record('a'), record('b')]
        self.assertEqual(freeze(iter(rows), 'iterator'), freeze(rows, 'iterator'))
        self.assertEqual(score_records(self.panel, iter(rows)), score_records(self.panel, rows))

    def test_rejects_malformed_references_and_rates(self):
        for rate in (True, float('nan'), float('inf'), -0.1, 1.1):
            with self.subTest(rate=rate), self.assertRaisesRegex(ValueError, 'resolve rate'):
                score_records(self.panel, [{**record(), 'resolve_rate': rate}])
        for kind in ('base', 'scope', 'metrics'):
            panel = copy.deepcopy(self.panel)
            ref = panel['tasks']['task'][0]
            if kind == 'base':
                ref['provenance']['base_commit'] = 'other'
            elif kind == 'scope':
                ref['metrics'].update(touched_files=['a.py'], excluded_files=['a.py'])
            else:
                del ref['metrics']['churn']
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                score_records(panel, [record()])

    def test_scope_requires_matching_paths_not_lengths(self):
        from parsimony.scoring import out_of_scope
        self.assertFalse(out_of_scope({'touched_files': ['a.py'], 'excluded_files': ['b.py']}))
        self.assertFalse(out_of_scope({'touched_files': ['a.py', 'b.py'],
                                       'excluded_files': ['a.py', 'a.py']}))
        self.assertTrue(out_of_scope({'touched_files': ['a.py'], 'excluded_files': ['a.py']}))

    def test_blend_and_rewrite_cost(self):
        refs = self.panel['tasks']['task']
        value = task_score(record('candidate', net=10, churn=20), refs)
        self.assertAlmostEqual(value['score'], 34)
        rewrite = task_score(record('rewrite', net=4, churn=1000), refs)
        small = task_score(record('small', net=5, churn=9), refs)
        self.assertAlmostEqual(rewrite['score'], 80.2)
        self.assertGreater(small['score'], rewrite['score'])

    def test_reference_panel_average_is_midpoint(self):
        refs = [record('a', net=5, churn=9), record('b'), record('c', net=10, churn=30)]
        values = score_records(self.panel, refs)
        self.assertAlmostEqual(sum(r['score'] for r in values) / len(values), 50.5)

    def test_out_of_scope_success_is_unmeasured_not_perfect(self):
        refs = self.panel['tasks']['task']
        hidden = record('hidden', net=0, churn=0)
        hidden['metrics'].update(touched_files=['setup.py'], excluded_files=['setup.py'])
        value = task_score(hidden, refs)
        self.assertEqual((value['status'], value['score'], value['lower'], value['upper']),
                         ('out_of_scope', None, 1, 100))
        self.assertIsNone(score_records(self.panel, [hidden])[0]['score'])
        # Nor may it calibrate a reference panel.
        with self.assertRaisesRegex(ValueError, 'no successful reference'):
            freeze([hidden], 'hidden-only')

    def test_ties_and_self_reference(self):
        panel = freeze([record()], 'self')
        result = score_records(panel, [record()])[0]
        self.assertAlmostEqual(result['score'], 50.5)

    def test_failure_penalties(self):
        refs = freeze([record()], 'failure')['tasks']['task']
        self.assertEqual(task_score(record(resolved=False, net=0, churn=0), refs)['score'], 0)
        self.assertAlmostEqual(task_score(record(resolved=False), refs)['score'], -12.5)
        self.assertAlmostEqual(task_score(record(resolved=False, net=-10), refs)['score'], -2.5)
        worst_success = task_score(record(net=1000000, churn=1000000), refs)['score']
        self.assertEqual(worst_success, 1)
        self.assertGreater(worst_success, task_score(record(resolved=False, net=0, churn=0), refs)['score'])
        worse_failure = task_score(record(resolved=False, net=100, churn=100), refs)['score']
        self.assertLess(worse_failure, -12.5)

    def test_zero_baseline_and_equal_task_weights(self):
        panel = freeze([record(task='tiny', net=0, churn=0),
                        record(task='large', net=1000000, churn=1000000)], 'sizes')
        result = score_records(panel, [record(task='tiny', net=2, churn=2),
                                       record(task='large', net=2, churn=2)])[0]
        self.assertEqual(result['score'], 50.5)  # (1 + 100) / 2
        failed = task_score(record(resolved=False, net=0, churn=0), panel['tasks']['tiny'])
        self.assertEqual(failed['score'], 0)

    def test_missing_records_and_unknown_evaluation(self):
        r = record()
        r['metrics'] = None
        r['analysis_status'] = 'error'
        result = score_records(self.panel, [r])[0]
        self.assertIsNone(result['score'])
        self.assertEqual((result['lower'], result['upper']), (1, 100))
        r['resolved'] = False
        r['published_result_categories'] = ['no_logs']
        result = score_records(self.panel, [r])[0]
        self.assertEqual((result['lower'], result['upper']), (-25, 100))
        r['published_result_categories'] = ['unresolved']
        self.assertEqual(score_records(self.panel, [r])[0]['upper'], 0)
        r['task_id'] = 'outside-cohort'
        self.assertEqual(score_records(self.panel, [r])[0]['scored_tasks'], 0)

    def test_no_generation_distinct_from_missing_patch(self):
        r = record(resolved=False)
        r['metrics'] = None
        r['analysis_status'] = 'not_resolved'
        r['published_result_categories'] = ['no_generation']
        self.assertEqual(score_records(self.panel, [r])[0]['score'], 0)
        r['provenance']['patch_sha256'] = __import__('hashlib').sha256(b'nonempty').hexdigest()
        with self.assertRaisesRegex(ValueError, 'nonempty patch'):
            score_records(self.panel, [r])
        r['published_result_categories'] = ['unresolved']
        self.assertIsNone(score_records(self.panel, [r])[0]['score'])

    def test_measurement_tracks_are_frozen_and_must_match(self):
        records = [record('a'), record('b')]
        for r in records:
            r['measurement_track'] = track()
        panel = freeze(records, 'tracked')
        self.assertEqual(panel['measurement_track'], track())
        matching = record('candidate')
        matching['measurement_track'] = track()
        self.assertEqual(len(score_records(panel, [matching])), 1)

        mismatches = [track('typescript'), track(parser='parser-2'), None]
        for other in mismatches:
            mixed = [copy.deepcopy(records[0]), copy.deepcopy(records[1])]
            if other is None:
                mixed[1].pop('measurement_track')
            else:
                mixed[1]['measurement_track'] = other
            with self.subTest(other=other), self.assertRaisesRegex(ValueError, 'mixed measurement tracks'):
                freeze(mixed, 'mixed')

        wrong_candidate = record('candidate')
        wrong_candidate['measurement_track'] = track('javascript')
        with self.assertRaisesRegex(ValueError, 'incompatible measurement track'):
            score_records(panel, [wrong_candidate])

    def test_legacy_panel_does_not_gain_track_and_rejects_tracked_candidate(self):
        panel = freeze([record()], 'legacy')
        self.assertNotIn('measurement_track', panel)
        tracked = record('candidate')
        tracked['measurement_track'] = track()
        with self.assertRaisesRegex(ValueError, 'incompatible measurement track'):
            score_records(panel, [tracked])

    def test_freeze_does_not_change_when_scoring_and_rejects_duplicates(self):
        before = copy.deepcopy(self.panel)
        score_records(self.panel, [record('new')])
        self.assertEqual(self.panel, before)
        with self.assertRaises(ValueError):
            score_records(self.panel, [record(), record()])
        with self.assertRaises(ValueError):
            freeze([record(resolved=False)], 'no-successes')
        r = record()
        r['python_version'] = 'different'
        with self.assertRaises(ValueError):
            score_records(self.panel, [r])

    def test_quantile_rejects_empty_sequence(self):
        from parsimony.scoring import quantile
        with self.assertRaisesRegex(ValueError, 'at least one value'):
            quantile([], 0.5)
