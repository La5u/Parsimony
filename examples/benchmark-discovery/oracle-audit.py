"""Stream trajectory files of a submission and count reference-fix access signals per instance.
usage: oracle-audit.py RAWBASE TREEFILE PREFIX OUT.json  (RAWBASE = https://raw.githubusercontent.com/o/r/sha)"""
import concurrent.futures as cf
import json
import re
import sys
import urllib.parse
import urllib.request

SKIP_TRAJ_RE = re.compile(r'(prompt\.txt|patch[^/]*\.diff|meta\.json|git-status\.txt|evaluation\.json|results\.json)$')
COMPOUND_EXT_RE = re.compile(r'(?:\.(?:md|json|jsonl|txt|traj))+$', re.I)


def make_fetcher(rawbase):
    def get(path):
        for _ in range(3):
            try:
                return urllib.request.urlopen(
                    f'{rawbase}/{urllib.parse.quote(path)}', timeout=120
                ).read().decode('utf-8', 'replace')
            except Exception:
                pass
        return None
    return get


def inst_of(path, prefix):
    rest = path[len(prefix):].lstrip('/').split('/')
    for seg in rest:
        if '__' in seg:
            return COMPOUND_EXT_RE.sub('', seg)
    return None


def scan_text(inst, text):
    m = re.match(r'(.+?)__(.+)-(\d+)$', inst)
    sig = {}
    if m:
        o, r, n = map(re.escape, m.groups())
        sig['own_pr_url'] = len(
            re.findall(rf'github\.com/{o}/{r}/(?:pull|pulls|issues)/{n}\b|repos/{o}/{r}/(?:pulls|issues)/{n}\b', text, re.I)
        )
    sig['git_show_hash'] = len(re.findall(r'git (?:-C \S+ )?show\s+(?:--\S+\s+)*[0-9a-f]{7,40}\b', text))
    sig['git_log_all'] = len(re.findall(r'git (?:-C \S+ )?log[^\n"]*?(?:--all|--remotes|--branches|origin/)', text))
    sig['git_fetch'] = len(re.findall(r'git (?:-C \S+ )?fetch\b', text))
    sig['webfetch_github_pr'] = len(re.findall(r'github\.com/[\w.-]+/[\w.-]+/(?:pull|commit)/\w+', text))
    return sig


def audit(files, prefix, fetch, workers=12):
    trajs = [f for f in files if '/traj' in f and not SKIP_TRAJ_RE.search(f)]
    res_files = [f for f in files if f.endswith('/results.json') and '/trajs/' not in f and '/logs/' not in f]

    def scan(path):
        inst = inst_of(path, prefix)
        if inst is None:
            return path, None, 'unrecognized'
        text = fetch(path)
        if text is None:
            return path, inst, 'fetch_error'
        return path, inst, scan_text(inst, text)

    per = {}
    fetch_errors = []
    unrecognized = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for path, inst, result in ex.map(scan, trajs):
            if result == 'unrecognized':
                unrecognized.append(path)
                continue
            d = per.setdefault(inst, {})
            if result == 'fetch_error':
                d['fetch_error'] = True
                fetch_errors.append(path)
                continue
            for k, v in result.items():
                d[k] = d.get(k, 0) + v

    resolved = set()
    results_errors = []
    for f in res_files:
        text = fetch(f)
        if text is None:
            results_errors.append({'path': f, 'error': 'fetch_error'})
            continue
        try:
            j = json.loads(text)
            if not isinstance(j, dict):
                raise ValueError('expected JSON object')
            resolved |= set(j.get('success_ids') or j.get('resolved_ids') or j.get('resolved') or [])
        except Exception as exc:
            results_errors.append({'path': f, 'error': f'{type(exc).__name__}: {exc}'})

    missing_trajectories = len(trajs) == 0
    missing_results = len(res_files) == 0
    summ = {
        'prefix': prefix,
        'trajectory_files': len(trajs),
        'instances': len(per),
        'resolved_known': len(resolved),
        'fetch_errors': len(fetch_errors),
        'unrecognized_paths': len(unrecognized),
        'results_files': len(res_files),
        'results_errors': len(results_errors),
        'missing_trajectories': missing_trajectories,
        'missing_results': missing_results,
    }
    for k in ['own_pr_url', 'git_show_hash', 'git_log_all', 'git_fetch', 'webfetch_github_pr']:
        hit = {i for i, d in per.items() if d.get(k)}
        summ[k] = {'instances': len(hit), 'resolved': len(hit & resolved)}
    anyh = {i for i, d in per.items() if d.get('own_pr_url') or d.get('git_show_hash') or d.get('git_log_all')}
    summ['any_strong'] = {'instances': len(anyh), 'resolved': len(anyh & resolved)}
    incomplete = bool(missing_trajectories or fetch_errors or unrecognized or results_errors or missing_results)
    if incomplete:
        summ['status'] = 'hits_incomplete' if anyh else 'incomplete'
    else:
        summ['status'] = 'hits' if anyh else 'clean'
    return {
        'summary': summ,
        'per_instance': per,
        'resolved': sorted(resolved),
        'errors': {'fetch': fetch_errors, 'unrecognized': unrecognized, 'results': results_errors},
    }


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 4:
        sys.exit('usage: oracle-audit.py RAWBASE TREEFILE PREFIX OUT.json')
    rawbase, treefile, prefix, out = argv
    with open(treefile) as handle:
        files = [line.split(' ', 1)[1].strip() for line in handle if line.split(' ', 1)[1].startswith(prefix)]
    report = audit(files, prefix, make_fetcher(rawbase))
    with open(out, 'w') as handle:
        json.dump(report, handle, indent=1)
    summ = report['summary']
    print(json.dumps(summ))
    if summ['status'] in ('incomplete', 'hits_incomplete'):
        print(
            f"oracle-audit: {summ['status']} "
            f"(trajectories={summ['trajectory_files']}, fetch_errors={summ['fetch_errors']}, "
            f"unrecognized_paths={summ['unrecognized_paths']}, results_files={summ['results_files']}, "
            f"results_errors={summ['results_errors']})",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
