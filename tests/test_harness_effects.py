from itertools import product
import json
from pathlib import Path
import unittest

from parsimony import harness_effects as effects


def cells(fn):
    return {(m, e, h): {'net_units': fn(m, e, h)}
            for m, e, h in product('ab', ('low', 'high'), 'xy')}


class HarnessEffectTests(unittest.TestCase):
    def test_matched_switches_exclude_incomplete_harness_and_weight_tasks_equally(self):
        one = cells(lambda m, e, h: 2 if m == 'a' else 6)
        two = cells(lambda m, e, h: 0 if h == 'x' else -1)
        two['a', 'low', 'z'] = {'net_units': 2000}
        three = dict(one)
        del three['a', 'low', 'x']
        tasks = {('py', '1', 'r'): one, ('py', '2', 's'): two, ('go', '3', 't'): three}
        result = effects.paired(tasks, 'net_units', ['a', 'b'])
        self.assertEqual(result['tasks'], 2)
        self.assertEqual(result['cells'], 16)
        self.assertEqual(result['harness_larger_tasks'], 1)
        self.assertEqual(result['gaps'], dict(harness=1, model=.5, effort=0))
        self.assertEqual(result['harness_minus_model_range'], [-1, 2])

    def test_recovers_pure_factor_and_centers_task_means(self):
        for factor, i in [('model', 0), ('effort', 1), ('harness', 2)]:
            # log(1 + x) is additive across task and the single active factor.
            tasks = {('py', str(k), str(k)): cells(
                lambda *args: k * (2 if args[i] in ('a', 'low', 'x') else 1) - 1) for k in (1, 2, 4)}
            columns, rows, models = effects.design(tasks)
            self.assertEqual(models, ['a', 'b'])
            fit = effects.decompose(tasks, 'net_units', columns, rows)
            self.assertAlmostEqual(fit['task_share'], 8 / 11, places=6)
            self.assertEqual(fit['held_out_r2'], 1)
            self.assertEqual(fit['unique'], {k: int(k == factor) for k in effects.FACTORS})

    def test_held_out_reversal_costs_more_than_predicting_zero(self):
        tasks = {('py', str(k), str(k)): cells(lambda m, e, h: int(h == k)) for k in 'xy'}
        columns, rows, _ = effects.design(tasks)
        result = effects.decompose(tasks, 'net_units', columns, rows)
        self.assertEqual(result['held_out_r2'], -3)
        self.assertEqual(result['unique']['harness'], -3)

    def test_unidentified_and_constant_cases(self):
        with self.assertRaisesRegex(ValueError, 'singular'):
            effects.fit([[1, 1, 1]] * 3, [0, 1])
        tasks = {('py', 'one', 'r'): cells(lambda *args: 0)}
        columns, rows, models = effects.design(tasks)
        self.assertIsNone(effects.decompose(tasks, 'net_units', columns, rows))
        self.assertIsNone(effects.paired(tasks, 'net_units', models)['harness_minus_model_range'])

    def test_frozen_effects(self):
        path = Path(__file__).resolve().parents[1] / 'examples/ranking-diagnostics/harness-effects.json'
        report = json.loads(path.read_text())
        self.assertEqual((report['attempts'], report['cells']), (21746, 10616))
        self.assertEqual(report['metrics']['net_units']['matched']['tasks'], 84)
        self.assertEqual(path.with_suffix('.md').read_text(), effects.markdown(report))
