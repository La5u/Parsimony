"""Measure self-run diffs with a pinned analyzer checkout; outcomes are written not_graded.

Uses the analyzer from ANALYZER_CHECKOUT (a clean worktree of the commit that measured the published
board, so units are comparable) and the DeepSWE reference solutions as the human patch. One JSONL per
configuration, containing every finished attempt; unfinished planned attempts are simply absent and
counted against the planned population on the page, never as zero. Afterwards run
``grade.py --apply`` to restore the self-graded outcomes.

    python examples/self-run/measure.py ANALYZER_CHECKOUT DEEPSWE_CHECKOUT --cache DIR
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def git_head(repo: Path) -> str:
    result = subprocess.run(['git', '-C', str(repo), 'rev-parse', 'HEAD'],
                            capture_output=True, text=True)
    if result.returncode != 0:
        raise ValueError(f'{repo}: not a git checkout: {result.stderr.strip()}')
    return result.stdout.strip()


def validate_commits(analyzer: Path, checkout: Path, plan: dict, loaded_commit: str | None,
                     *, population_path: Path | None = None, allow_analyzer_mismatch: bool = False) -> None:
    """Verify DeepSWE checkout, analyzer worktree, and published board analyzer commit align."""
    if loaded_commit is None:
        raise ValueError('analyzer checkout is dirty or not a git worktree')
    analyzer_head = git_head(analyzer)
    if analyzer_head != loaded_commit:
        raise ValueError(f'loaded analyzer commit {loaded_commit} differs from {analyzer} HEAD {analyzer_head}')
    deepswe_head = git_head(checkout)
    if deepswe_head != plan['deepswe_commit']:
        raise ValueError(f'DeepSWE checkout is at {deepswe_head}, plan requires {plan["deepswe_commit"]}')
    if population_path is None:
        population_path = HERE.parent / f"deepswe-{plan['language']}" / 'population.json'
    if population_path.exists():
        expected_analyzer = json.loads(population_path.read_text()).get('analyzer_commit')
        if expected_analyzer and loaded_commit != expected_analyzer and not allow_analyzer_mismatch:
            raise ValueError(
                f'analyzer commit {loaded_commit} differs from published board {population_path.name} '
                f'commit {expected_analyzer} (pass --allow-analyzer-mismatch to override)'
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('analyzer', type=Path, help='clean worktree of the published board analyzer commit')
    parser.add_argument('checkout', type=Path, help='datacurve-ai/deep-swe checkout at the pinned commit')
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, default=HERE / 'results')
    parser.add_argument('--allow-analyzer-mismatch', action='store_true',
                        help='allow measuring with an analyzer commit different from the published board')
    args = parser.parse_args()
    sys.path.insert(0, str(args.analyzer.resolve()))
    from parsimony.artifacts import Cache
    from parsimony.benchmark import analyze_submission, analyzer_identity
    from parsimony.deepswe import dataset_rows, read_tasks

    plan = json.loads((HERE / 'plan.json').read_text())
    commit, source = analyzer_identity()
    try:
        validate_commits(args.analyzer, args.checkout, plan, commit,
                         allow_analyzer_mismatch=args.allow_analyzer_mismatch)
    except ValueError as exc:
        parser.exit(1, f'error: {exc}\n')
    tasks = {t['task']: t for t in read_tasks(args.checkout, plan['language'])}
    cache = Cache(args.cache)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for config in plan['configurations']:
        runs = sorted((HERE / 'runs' / config['id']).glob('*/meta.json'))
        if not runs:
            continue
        planned = [t['task'] for t in plan['tasks'][:config['tasks']]]
        population = len(planned) * plan['attempts']
        metas = {(m := json.loads(p.read_text()))['item']: (m, p.parent / 'patch.diff') for p in runs}
        rows = [r for r in dataset_rows([tasks[t] for t in planned], plan['attempts']) if r['instance_id'] in metas]
        predictions = {item: path.read_text() for item, (meta, path) in metas.items()}
        # Ungraded attempts are measured through the failed-patch path, then relabelled not_graded.
        submission = dict(agent=f"self-run-v1_{config['id']}", predictions=predictions, resolved=set(),
                          evaluated=set(predictions), result_details=dict(unresolved=sorted(predictions)),
                          prediction_locations={item: f"examples/self-run/runs/{config['id']}/{item.replace('#', '__')}/patch.diff"
                                                for item in predictions},
                          provenance=dict(prediction_url='examples/self-run/runs', results_url=None, layout='self-run-v1',
                                          config=config['id'], harness=config['harness'], provider=config['provider'],
                                          model=config['model'], reasoning_effort=config['effort'],
                                          deepswe_commit=plan['deepswe_commit'], self_run=True, ref=commit,
                                          # Contributed runs name who ran them; the owner's own runs have no contributor.
                                          **({'contributor': config['contributor']} if config.get('contributor') else {})))
        out = args.output_dir / f"{config['id']}.jsonl"
        with out.open('w') as handle:
            for record in analyze_submission(submission, cache, dataset=rows, include_failed=True):
                meta = metas[record['task_id']][0]
                if record['provenance']['patch_sha256'] != meta['patch_sha256']:
                    parser.exit(1, f"error: {config['id']} {record['task_id']}: patch.diff hash differs from meta.json\n")
                record.update(resolved=False, published_result_categories=['not_graded'], evaluation_result='not_graded',
                              published_resolved_count=None, resolve_rate=None, benchmark_tasks=population, self_run=True)
                record['provenance'].update(harness_version=meta['harness_version'], run_status=meta['status'],
                                            run_seconds=meta['seconds'], network_commands=meta['network_commands'],
                                            run_patch_sha256=meta['patch_sha256'])
                handle.write(json.dumps(record, sort_keys=True) + '\n')
        print(f'{out}: {len(predictions)} of {population} planned attempts', file=sys.stderr)
    print(f'analyzer {commit} source {source}', file=sys.stderr)


if __name__ == '__main__':
    main()
