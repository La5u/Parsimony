"""Focused regression tests for oracle-audit.py, self-run grade.py, measure.py, and run.py."""
import hashlib
import importlib.util
import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class OracleAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module('oracle_audit', ROOT / 'examples/benchmark-discovery/oracle-audit.py')

    def test_compound_extensions_stripped_for_own_pr_url(self):
        prefix = 'sub/run'
        self.assertEqual(self.mod.inst_of('sub/run/trajs/org__repo-42.traj.json', prefix), 'org__repo-42')
        self.assertEqual(self.mod.inst_of('sub/run/trajs/org__repo-42.traj.jsonl', prefix), 'org__repo-42')
        files = ['sub/run/trajs/org__repo-42.traj.json', 'sub/run/results.json']
        blobs = {
            files[0]: 'curl https://github.com/org/repo/pull/42',
            files[1]: json.dumps({'resolved': ['org__repo-42']}),
        }
        report = self.mod.audit(files, prefix, blobs.get, workers=1)
        self.assertEqual(report['summary']['status'], 'hits')
        self.assertEqual(report['summary']['own_pr_url'], {'instances': 1, 'resolved': 1})
        self.assertEqual(report['summary']['any_strong'], {'instances': 1, 'resolved': 1})

    def test_clean_audit_reports_clean_status(self):
        prefix = 'sub/run'
        files = ['sub/run/trajs/org__repo-1.traj.json', 'sub/run/results.json']
        blobs = {files[0]: 'pytest -q', files[1]: json.dumps({'resolved': ['org__repo-1']})}
        report = self.mod.audit(files, prefix, blobs.get, workers=1)
        self.assertEqual(report['summary']['status'], 'clean')
        self.assertEqual(report['summary']['fetch_errors'], 0)
        self.assertEqual(report['summary']['unrecognized_paths'], 0)
        self.assertEqual(report['summary']['results_errors'], 0)

    def test_fetch_unrecognized_missing_and_parse_errors_are_not_silent_clean(self):
        prefix = 'sub/run'
        # Missing trajectories & missing results
        empty = self.mod.audit([], prefix, lambda p: None, workers=1)
        self.assertEqual(empty['summary']['status'], 'incomplete')
        self.assertTrue(empty['summary']['missing_trajectories'])
        self.assertTrue(empty['summary']['missing_results'])

        # Fetch failure + unrecognized path + corrupt results.json
        files = [
            'sub/run/trajs/org__repo-1.traj.json',
            'sub/run/trajs/no_instance_id.json',
            'sub/run/results.json',
        ]
        blobs = {'sub/run/results.json': '{not-json'}
        report = self.mod.audit(files, prefix, blobs.get, workers=1)
        summ = report['summary']
        self.assertEqual(summ['status'], 'incomplete')
        self.assertEqual(summ['fetch_errors'], 1)
        self.assertEqual(summ['unrecognized_paths'], 1)
        self.assertEqual(summ['results_errors'], 1)
        self.assertEqual(report['errors']['fetch'], ['sub/run/trajs/org__repo-1.traj.json'])
        self.assertEqual(report['errors']['unrecognized'], ['sub/run/trajs/no_instance_id.json'])

        # main() returns non-zero on incomplete audit
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            tree = tmp / 'tree.txt'
            tree.write_text('blob sub/run/trajs/org__repo-1.traj.json\nblob sub/run/results.json\n')
            out = tmp / 'out.json'
            with mock.patch.object(self.mod, 'make_fetcher', return_value=blobs.get):
                stdout, stderr = io.StringIO(), io.StringIO()
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    rc = self.mod.main(['https://example.invalid', str(tree), prefix, str(out)])
            self.assertEqual(rc, 2)
            self.assertIn('incomplete', stderr.getvalue())


class SelfRunAuditFixesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grade = load_module('self_run_grade', ROOT / 'examples/self-run/grade.py')
        cls.measure = load_module('self_run_measure', ROOT / 'examples/self-run/measure.py')
        cls.runner = load_module('self_run_run', ROOT / 'examples/self-run/run.py')

    def _setup_grade_fixture(self, tmp, *, measured_hash, run_hash, grade_hash):
        (tmp / 'results').mkdir()
        item_dir = tmp / 'runs' / 'cfg' / 'task__1'
        item_dir.mkdir(parents=True)
        record = {
            'task_id': 'task#1',
            'resolved': False,
            'evaluation_result': 'not_graded',
            'published_result_categories': ['not_graded'],
            'provenance': {'patch_sha256': measured_hash, 'run_patch_sha256': run_hash},
        }
        (tmp / 'results' / 'cfg.jsonl').write_text(json.dumps(record) + '\n')
        grade = {'outcome': 'pass', 'grader': 'self-graded-arm64-v1', 'patch_sha256': grade_hash}
        (item_dir / 'grade.json').write_text(json.dumps(grade) + '\n')

    def test_grade_verifies_measured_patch_sha256_and_empty_none_hash(self):
        empty = hashlib.sha256(b'').hexdigest()
        good = hashlib.sha256(b'diff').hexdigest()
        other = hashlib.sha256(b'tampered').hexdigest()

        # Mismatched analyzer measured patch_sha256 must fail even if run_patch_sha256 matches
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_grade_fixture(Path(tmp), measured_hash=other, run_hash=good, grade_hash=good)
            with self.assertRaises(SystemExit):
                self.grade.apply_grades(Path(tmp))

        # grade['patch_sha256'] is None must reject non-empty measured/run hashes
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_grade_fixture(Path(tmp), measured_hash=good, run_hash=good, grade_hash=None)
            with self.assertRaises(SystemExit):
                self.grade.apply_grades(Path(tmp))

        # grade['patch_sha256'] is None succeeds when both measured and run hashes equal sha256(b'')
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_grade_fixture(Path(tmp), measured_hash=empty, run_hash=empty, grade_hash=None)
            with redirect_stdout(io.StringIO()):
                self.grade.apply_grades(Path(tmp))
            applied = json.loads((Path(tmp) / 'results' / 'cfg.jsonl').read_text().splitlines()[0])
            self.assertTrue(applied['resolved'])

        # Matching hashes succeed
        with tempfile.TemporaryDirectory() as tmp:
            self._setup_grade_fixture(Path(tmp), measured_hash=good, run_hash=good, grade_hash=good)
            with redirect_stdout(io.StringIO()):
                self.grade.apply_grades(Path(tmp))
            applied = json.loads((Path(tmp) / 'results' / 'cfg.jsonl').read_text().splitlines()[0])
            self.assertEqual(applied['evaluation_result'], 'resolved')

    def test_measure_validates_deepswe_and_analyzer_commit_alignment(self):
        plan = {'deepswe_commit': 'a' * 40, 'language': 'python'}
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            pop = tmp / 'population.json'
            pop.write_text(json.dumps({'analyzer_commit': 'b' * 40}))

            def fake_head(repo):
                return 'b' * 40 if repo.name == 'analyzer' else 'a' * 40

            with mock.patch.object(self.measure, 'git_head', side_effect=fake_head):
                self.measure.validate_commits(tmp / 'analyzer', tmp / 'deepswe', plan, 'b' * 40, population_path=pop)
                # Loaded analyzer commit mismatch against analyzer checkout HEAD fails
                with self.assertRaisesRegex(ValueError, 'loaded analyzer commit'):
                    self.measure.validate_commits(
                        tmp / 'analyzer', tmp / 'deepswe', plan, 'c' * 40,
                        population_path=pop,
                    )
                # DeepSWE commit mismatch fails
                with self.assertRaisesRegex(ValueError, 'DeepSWE checkout'):
                    self.measure.validate_commits(
                        tmp / 'analyzer', tmp / 'deepswe', {**plan, 'deepswe_commit': 'd' * 40}, 'b' * 40,
                        population_path=pop,
                    )
            # Analyzer mismatch with explicit override passes when analyzer HEAD matches loaded_commit
            with mock.patch.object(self.measure, 'git_head', side_effect=lambda r: 'c' * 40 if r.name == 'analyzer' else 'a' * 40):
                with self.assertRaisesRegex(ValueError, 'published board'):
                    self.measure.validate_commits(tmp / 'analyzer', tmp / 'deepswe', plan, 'c' * 40, population_path=pop)
                self.measure.validate_commits(
                    tmp / 'analyzer', tmp / 'deepswe', plan, 'c' * 40,
                    population_path=pop, allow_analyzer_mismatch=True,
                )

    def test_codex_summarize_clears_stale_error_on_turn_completed(self):
        transcript = '\n'.join([
            json.dumps({'type': 'error', 'message': 'rate limit hit, retrying'}),
            json.dumps({'type': 'turn.completed', 'usage': {'input_tokens': 10, 'output_tokens': 5}}),
        ])
        stop, error, usage = self.runner.summarize({'harness': 'codex'}, transcript)
        self.assertEqual(stop, 'completed')
        self.assertIsNone(error)
        self.assertEqual(usage, {'input_tokens': 10, 'output_tokens': 5})

        # Trailing failure still surfaces error
        failed = transcript + '\n' + json.dumps({'type': 'turn.failed', 'error': {'message': 'fatal'}})
        stop, error, _ = self.runner.summarize({'harness': 'codex'}, failed)
        self.assertEqual(stop, 'failed')
        self.assertEqual(error, 'fatal')


if __name__ == '__main__':
    unittest.main()
