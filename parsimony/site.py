"""Build the static results website from a frozen panel and measured JSONL (offline)."""
import argparse
from datetime import date
import hashlib
from html import escape
import json
from math import fsum
from operator import itemgetter
import random
import re
import statistics
from pathlib import Path

from .benchmark import read_jsonl
from .deepswe import cluster, display_name
from .external import attach
from . import hlb, multilingual
from .scoring import UNCALIBRATED, VERSION, measured, out_of_scope, quantile, score_records
from . import storage

TEMPLATE = Path(__file__).resolve().parent / 'template.html'
RELEASE_DATES = Path(__file__).resolve().parent.parent / 'examples/external/model-release-dates.json'
ICONS = Path(__file__).resolve().parent / 'icons.json'
CUSTOM_JS = Path(__file__).resolve().parent.parent / 'site' / 'custom-benchmark.js'
SITE_URL = 'https://parsimony.lasu.dev'
PREFIX = re.compile(r'^\d{8}_mini-v[\d.]+[_-]')
VERSION_OF = re.compile(r'^\d{8}_mini-(v[\d.]+)[_-]')
NAMES = {'claude-4-6-opus': 'Claude Opus 4.6', 'claude-4-5-sonnet-high': 'Claude Sonnet 4.5 (high)',
         'claude-4-5-haiku-high': 'Claude Haiku 4.5 (high)', 'deepseek-3-2-high': 'DeepSeek V3.2 (high)',
         'gemini-3-flash-high': 'Gemini 3 Flash (high)', 'gemini-3-5-flash': 'Gemini 3.5 Flash', 'glm-5-high': 'GLM-5 (high)',
         'glm-5.1-evalscope': 'GLM-5.1 · EvalScope',
         'gpt-5-2-high': 'GPT-5.2 (high)', 'gpt-5-mini': 'GPT-5 mini', 'kimi-k2-5-high': 'Kimi K2.5 (high)',
         'minimax-2-5-high': 'MiniMax M2.5 (high)', 'claude-4-5-opus-high': 'Claude Opus 4.5 (high)',
         'gpt-5-2-codex': 'GPT-5.2 Codex', 'gemini-3-pro-high': 'Gemini 3 Pro (high)',
         'Llama-4-Maverick-17B-Instruct': 'Llama 4 Maverick', 'claude-3-7-sonnet-20250219': 'Claude 3.7 Sonnet',
         'claude-sonnet-4-20250514': 'Claude Sonnet 4', 'gemini-2.5-pro': 'Gemini 2.5 Pro', 'o3-2025-04-16': 'o3',
         'claude-4-opus-20250514': 'Claude Opus 4', 'gpt-5-nano': 'GPT-5 nano', 'gpt-5': 'GPT-5',
         'gpt-oss-120b': 'gpt-oss-120b', 'glm-4.5': 'GLM-4.5', 'gemini-3-pro-preview-20251118': 'Gemini 3 Pro (preview)',
         'gpt-5.1-2025-11-13': 'GPT-5.1', 'gpt-5.1-codex': 'GPT-5.1 Codex', 'minimax-m2': 'MiniMax M2',
         'glm-4.6': 'GLM-4.6', 'devstral-2512': 'Devstral 2512', 'devstral-small-2512': 'Devstral Small 2512',
         'kimi-k2-thinking': 'Kimi K2 Thinking', 'gpt-5.2-2025-12-11': 'GPT-5.2',
         'gpt-5.2-2025-12-11-high': 'GPT-5.2 (high)', 'sonnet-4-5-20250929': 'Claude Sonnet 4.5',
         'claude-opus-4-5-20251101': 'Claude Opus 4.5', 'deepseek-v3.2-reasoner': 'DeepSeek V3.2 (reasoner)',
         'o4-mini-2025-04-16': 'o4-mini', 'qwen3-coder-480b-a35b-instruct': 'Qwen3-Coder 480B',
         'qwen2-5-coder-32b-instruct': 'Qwen2.5-Coder 32B', 'kimi-k2-instruct': 'Kimi K2 Instruct',
         'live-lite-gpt-5.6-sol-slingshot-3.4.0': 'GPT-5.6 Sol · Slingshot 3.4.0',
         'live-lite-gpt-5.5-agav-0.2.0-beta.2': 'GPT-5.5 · agav 0.2.0-beta.2',
         'live-lite-deepseek-v4.1-flash-tianxicode-0.1.423': 'DeepSeek V4.1 Flash · TianxiCode 0.1.423',
         'live-lite-claude-opus-4.8-aiwork': 'Claude Opus 4.8 · AiWork.Code',
         'live-lite-claude-opus-5.5-xhigh-aiwork': 'Claude Opus 5.5 (xhigh) · AiWork.Code (open network)',
         'live-multilang-gpt-5.6-sol-slingshot-3.4.0': 'GPT-5.6 Sol · Slingshot 3.4.0',
         'live-multilang-gpt-5.5-slingshot-3.0.0': 'GPT-5.5 · Slingshot 3.0.0',
         'live-multilang-gpt-5.5-slingshot-2.6.0': 'GPT-5.5 · Slingshot 2.6.0',
         'live-multilang-claude-sonnet-4.5-slingshot-2.6.0': 'Claude Sonnet 4.5 · Slingshot 2.6.0',
         'live-multilang-claude-opus-4.6-ami-agent-0.7.0': 'Claude Opus 4.6 · AMI Agent 0.7.0',
         'live-multilang-claude-sonnet-4.6-ami-agent-0.7.0': 'Claude Sonnet 4.6 · AMI Agent 0.7.0',
         'live-multilang-claude-haiku-4.5-ami-agent-0.7.0': 'Claude Haiku 4.5 · AMI Agent 0.7.0',
         'live-multilang-gemini-3.1-pro-preview-ami-agent-0.7.0': 'Gemini 3.1 Pro Preview · AMI Agent 0.7.0',
         'live-multilang-gemini-3.6-flash-ami-agent-0.7.0': 'Gemini 3.6 Flash · AMI Agent 0.7.0',
         'live-multilang-qwen3.8-27b-ami-agent-0.7.2': 'Qwen3.8-27B · AMI Agent 0.7.2',
         'live-multilang-deepseek-v4.1-flash-tianxicode-0.1.486': 'DeepSeek V4.1 Flash · TianxiCode 0.1.486',
         'live-multilang-gpt-6-astra-harnessopt-codex': 'GPT-6 Astra (high) · HarnessOpt-Codex',
         'live-multilang-claude-4-5-sonnet-claudecode': 'Claude Sonnet 4.5 · Claude Code',
         'live-multilang-deepseek-v3.1-terminus-claudecode': 'DeepSeek V3.1 Terminus · Claude Code',
         'live-multilang-deepseek-v4-pro-claudecode': 'DeepSeek V4 Pro · Claude Code',
         'live-multilang-gpt-5-2-medium-claudecode': 'GPT-5.2 (medium) · Claude Code',
         'live-multilang-gpt-5.5-medium-claudecode': 'GPT-5.5 (medium) · Claude Code',
         'live-multilang-deepseek-v4-pro-openhands': 'DeepSeek V4 Pro · OpenHands',
         'live-multilang-gpt-5.5-medium-openhands': 'GPT-5.5 (medium) · OpenHands',
         'live-multilang-claude-4-5-sonnet-sweagent': 'Claude Sonnet 4.5 · SWE-agent',
         'live-multilang-deepseek-v3.1-terminus-sweagent': 'DeepSeek V3.1 Terminus · SWE-agent',
         'live-multilang-deepseek-v4-pro-sweagent': 'DeepSeek V4 Pro · SWE-agent',
         'live-multilang-gemini-3-flash-sweagent': 'Gemini 3 Flash · SWE-agent',
         'live-multilang-gpt-5.2-medium-sweagent': 'GPT-5.2 (medium) · SWE-agent',
         'live-multilang-gpt-5.5-medium-sweagent': 'GPT-5.5 (medium) · SWE-agent',
         'live-multilang-gpt-5.5-sweagent-medium': 'GPT-5.5 (medium) · SWE-agent',
         'sweeper-gpt-6-astra-codex': 'GPT-6 Astra (xhigh) · Codex',
         'sweeper-claude-fable-5-1-claude-code': 'Claude Fable 5.1 (xhigh) · Claude Code',
         'sweeper-claude-opus-5-claude-code': 'Claude Opus 5 (xhigh) · Claude Code',
         'sweeper-deepseek-v4-pro-deepseek-harness': 'DeepSeek V4 Pro (xhigh) · DeepSeek harness',
         'sweeper-deepseek-v4.1-flash-deepseek-harness': 'DeepSeek V4.1 Flash (xhigh) · DeepSeek harness',
         'sweeper-glm-5.3-codex': 'GLM-5.3 (max) · Codex',
         'sweeper-glm-5.3-flash-codex': 'GLM-5.3 Flash (max) · Codex',
         'sweeper-gpt-5.6-luna-codex': 'GPT-5.6 Luna (xhigh) · Codex',
         'sweeper-gpt-5.6-sol-codex': 'GPT-5.6 Sol (xhigh) · Codex',
         'sweeper-gpt-5.6-terra-codex': 'GPT-5.6 Terra (xhigh) · Codex',
         'sweeper-grok-4.6-cursor': 'Grok 4.6 (xhigh-fast) · Cursor',
         'sweeper-kimi-k3-kimi-code': 'Kimi K3 (high) · Kimi Code',
         'sweeper-muse-spark-1.3-muse-code': 'Muse Spark 1.3 (xhigh) · Muse Code',
         'sweeper-qwen3.8-flash-codex': 'Qwen3.8 Flash (xhigh) · Codex',
         'sweeper-qwen3.8-max-codex': 'Qwen3.8 Max (none) · Codex',
         'milestone-claude-code-opus-4.5': 'Claude Opus 4.5 · Claude Code',
         'milestone-claude-code-opus-4.6': 'Claude Opus 4.6 · Claude Code',
         'milestone-claude-code-sonnet-4.5': 'Claude Sonnet 4.5 · Claude Code',
         'milestone-claude-code-sonnet-4.6': 'Claude Sonnet 4.6 · Claude Code',
         'milestone-codex-gpt-5.2': 'GPT-5.2 · Codex',
         'milestone-codex-gpt-5.2-codex': 'GPT-5.2 Codex · Codex',
         'milestone-codex-gpt-5.3-codex': 'GPT-5.3 Codex · Codex',
         'milestone-gemini-cli-gemini-3-flash': 'Gemini 3 Flash · Gemini CLI',
         'milestone-gemini-cli-gemini-3-pro': 'Gemini 3 Pro · Gemini CLI',
         'milestone-gemini-cli-gemini-3.1-pro': 'Gemini 3.1 Pro · Gemini CLI',
         'polybench-claude-opus-4.8-hmigbot': 'Claude Opus 4.8 · HMigBot',
         'polybench-claude-opus-5.5-aiwork-code': 'Claude Opus 5.5 (high) · AiWork.Code',
         'polybench-claude-opus-5.5-jitto-build': 'Claude Opus 5.5 (high) · Jitto Build (Claude Code)',
         'polybench-gpt-5.6-sol-slingshot-3.4.0': 'GPT-5.6 Sol · Slingshot 3.4.0',
         'polybench-deepseek-v4-flash-mobile-coder-1.2.4': 'DeepSeek V4 Flash (max) · Mobile Coder 1.2.4'}


BENCHMARKS = {
    'verified': dict(name='SWE-bench Verified', url='https://www.swebench.com', reference="Maintainers' fix",
                     task_url='https://github.com/{owner}/{repo}/pull/{number}', task_link="Maintainers' pull request",
                     results="SWE-bench's published results", attempts=1),
    'deepswe': dict(name='DeepSWE', url='https://deepswe.datacurve.ai', reference='Reference solution',
                    task_url='https://github.com/datacurve-ai/deep-swe/tree/main/tasks/{task}', task_link='Task on GitHub',
                    results="DeepSWE's published results", attempts=4),
    'live': dict(name='SWE-bench Live Lite', url='https://swe-bench-live.github.io', reference='Reference solution',
                 task_url='https://github.com/{owner}/{repo}/pull/{number}', task_link="Maintainers' pull request",
                 results='public submitter evaluation reports', attempts=1,
                 harness_note='Each model uses its own agent, so this compares model + agent setups, not models alone.',
                 notice='Model names and pass/fail are reported by the submitters, not checked independently. '
                        "Runs that read their task's own upstream fix are left off: Claude Opus 5.5 · AiWork.Code "
                        '(withdrawn upstream) and DeepSeek V4.1 Flash · TianxiCode. In 2 of the 14 sample trajectories '
                        "GPT-5.6 Sol · Slingshot 3.4.0 publishes, it also fetches the task's pull request; its other "
                        'trajectories are not public.'),
    'live-multilang': dict(name='SWE-bench Live MultiLang', url='https://swe-bench-live.github.io', reference='Reference solution',
                           task_url='https://github.com/{owner}/{repo}/pull/{number}', task_link="Maintainers' pull request",
                           results='public submitter evaluation reports', attempts=1,
                           harness_note='Each model uses its own agent, so this compares model + agent setups, not models alone.',
                           notice='Model names and pass/fail are reported by the submitters, not checked independently. '
                                  "DeepSeek V4.1 Flash · TianxiCode is left off: it read its task's own upstream fix in "
                                  'many trajectories; SWE-bench-Live rejected its JavaScript/TypeScript submission for this.'),
    'sweeper': dict(name='SWEeper-Bench', url='https://sweeperbench.com', reference="Maintainers' fix",
                    task_url='https://github.com/{owner}/{repo}/pull/{number}', task_link="Maintainers' fix",
                    results="SWEeper's browser-agent verdicts (target + preservation)", attempts=1,
                    harness_note='Each model uses its own agent, so this compares model + agent setups, not models alone.',
                    notice="Outcomes are SWEeper's browser-agent verdicts (target + preservation), reported by the benchmark, not checked independently."),
    'milestone': dict(name='SWE-Milestone', url='https://swe-milestone.com', reference="Maintainers' commits",
                      task_url='{task}', task_link="Maintainers' commit", results="SWE-Milestone's own test verdicts", attempts=1,
                      harness_note='Each model uses its own agent, so this compares model + agent setups, not models alone.',
                      notice="Feature work, one milestone at a time. Pass/fail is SWE-Milestone's own test verdict, not checked independently."),
    'polybench': dict(name='SWE-PolyBench Verified', url='https://amazon-science.github.io/SWE-PolyBench/',
                      reference="Maintainers' fix", task_url='https://github.com/{owner}/{repo}/pull/{number}',
                      task_link="Maintainers' pull request", results='public submitter evaluation reports', attempts=1,
                      harness_note='Each model uses its own agent, so this compares model + agent setups, not models alone.',
                      notice='Results are reported by the submitters, not checked independently. Three runs come from '
                             'open, unmerged submission pull requests; Jitto Build reports 129 of its 294 resolved '
                             "patches are near-copies of the reference fix. DeepSeek V4 Flash · Mobile Coder is left off: "
                             "it fetched its task's own upstream fix in 151 of 382 trajectories."),
    'multilingual': dict(name='SWE-bench Multilingual', url='https://www.swebench.com/multilingual.html',
                         reference="Maintainers' fix", task_url='https://github.com/{owner}/{repo}/pull/{number}',
                         task_link="Maintainers' pull request", results="SWE-bench's published results and Rusta's export",
                         attempts=1,
                         harness_note='Most rows use mini-SWE-agent; the three Rusta rows use their own agent.',
                         notice='Pass/fail as published by SWE-bench (mini-SWE-agent runs) and by Rusta (its own export), '
                                'not rechecked. Tracks are assigned per repository; Rust, Java, C/C++ and Ruby tasks are left out.'),
    'hlb': dict(name='Harness comparison', url='https://huggingface.co/spaces/joelniklaus/harness-leaderboard',
                reference='Reference solution',
                task_url='https://github.com/datacurve-ai/deep-swe/tree/main/tasks/{task}', task_link='Task on GitHub',
                results="the Harness Leaderboard's published results", attempts=3,
                task_name='DeepSWE', compare_heading='Compare harnesses', credit="Joel Niklaus's Harness Leaderboard",
                og_image='og-harnesses.png?v=2026-12-19',
                og_alt='On 403 matched DeepSWE repairs, Mistral Vibe added 0.82× the net code of the human fix '
                       'and mini-SWE-agent added 0.96×. Overall solve rates were 51.0% and 55.3%.',
                setups='140 setups (GLM-5.3 Flash and DeepSeek V4.1 Flash at low/high effort, Ripple-65B Preview, '
                       'Inkling 2 Mini (max) and Qwen4-35B-A3B (high), each in 20 harnesses)',
                harness_note='Each row is one model in one harness, so the ratio compares harnesses as much as models.',
                notice="From Joel Niklaus's Harness Leaderboard (its pass/fail and exclusions), not rechecked. "
                       'Separate from the DeepSWE boards, which use mini-SWE-agent only.'),
}


def published_sources(benchmark, language='python', root=None):
    """Describe each frozen board population without selecting successful attempts."""
    root = Path(root) if root is not None else TEMPLATE.parent.parent
    github = 'https://github.com/La5u/Parsimony/blob/main/'
    boards = [
        ('DeepSWE · Python', 'deepswe', 'python', 'deepswe-python', 'population.json', 'python.html'),
        ('DeepSWE · JavaScript', 'deepswe', 'javascript', 'deepswe-javascript', 'population.json', 'javascript.html'),
        ('DeepSWE · TypeScript', 'deepswe', 'typescript', 'deepswe-typescript', 'population.json', 'typescript.html'),
        ('DeepSWE · Go', 'deepswe', 'go', 'deepswe-go-v2', 'population.json', 'go.html'),
        ('SWE-bench Verified', 'verified', 'python', 'mini-swe-agent-500', 'population.json', 'verified.html'),
        ('SWE-bench Live Lite', 'live', 'python', 'live-python', 'population-manifest.json', 'live.html'),
        ('SWE-bench Live MultiLang · JavaScript', 'live-multilang', 'javascript', 'live-javascript', 'population-manifest.json', 'live-javascript.html'),
        ('SWE-bench Live MultiLang · TypeScript', 'live-multilang', 'typescript', 'live-typescript', 'population-manifest.json', 'live-typescript.html'),
        ('SWE-bench Live MultiLang · Go', 'live-multilang', 'go', 'live-go', 'population-manifest.json', 'live-go.html'),
        ('SWEeper-Bench · PHP', 'sweeper', 'php', 'sweeper-php', 'population-manifest.json', 'sweeper-php.html'),
        ('SWE-Milestone · Go', 'milestone', 'go', 'swe-milestone-go', 'population-manifest.json', 'swe-milestone.html'),
        ('SWE-Milestone · TypeScript', 'milestone', 'typescript', 'swe-milestone-typescript', 'population-manifest.json', 'swe-milestone.html'),
        ('SWE-Milestone · Python', 'milestone', 'python', 'swe-milestone-python', 'population-manifest.json', 'swe-milestone.html'),
        ('SWE-PolyBench Verified · Python', 'polybench', 'python', 'polybench-python', 'population-manifest.json', 'polybench-python.html'),
        ('SWE-bench Multilingual · Go', 'multilingual', 'go', 'multilingual-go', 'population.json', 'multilingual-go.html'),
        ('SWE-bench Multilingual · JavaScript', 'multilingual', 'javascript', 'multilingual-javascript', 'population.json', 'multilingual-javascript.html'),
        ('SWE-bench Multilingual · TypeScript', 'multilingual', 'typescript', 'multilingual-typescript', 'population.json', 'multilingual-typescript.html'),
        ('SWE-bench Multilingual · PHP', 'multilingual', 'php', 'multilingual-php', 'population.json', 'multilingual-php.html'),
        ('Harness comparison · Python', 'hlb', 'python', 'hlb-deepswe-python', 'population.json', 'harnesses-python.html'),
        ('Harness comparison · JavaScript', 'hlb', 'javascript', 'hlb-deepswe-javascript', 'population.json', 'harnesses-javascript.html'),
        ('Harness comparison · TypeScript', 'hlb', 'typescript', 'hlb-deepswe-typescript', 'population.json', 'harnesses-typescript.html'),
        ('Harness comparison · Go', 'hlb', 'go', 'hlb-deepswe-go', 'population.json', 'harnesses-go.html'),
    ]
    sources = []
    for name, key, lang, directory, filename, board_url in boards:
        path = f'examples/{directory}/{filename}'
        raw = storage.read_bytes(root / path)
        manifest = json.loads(raw)
        tasks = manifest['tasks']
        attempts = BENCHMARKS[key]['attempts']
        if attempts > 1:
            groups = {}
            for task in tasks:
                base, separator, attempt = task.rpartition('#')
                if not separator or not base:
                    raise ValueError(f'{path}: invalid attempt ID {task!r}')
                groups.setdefault(base, set()).add(attempt)
            if any(ids != {str(k) for k in range(1, attempts + 1)} for ids in groups.values()):
                raise ValueError(f'{path}: each task must have {attempts} attempts (#1–#{attempts})')
            count = len(groups)
        else:
            count = len(tasks)
        sources.append(dict(name=name, benchmark=key, language=lang, tasks=count,
                            attempts_per_task=attempts, population_per_model=len(tasks),
                            active=(benchmark == key and language in (lang, None)), board_url=board_url,
                            report_url=github + f'examples/{directory}/README.md',
                            manifest_url=github + path, manifest_sha256=hashlib.sha256(raw).hexdigest(),
                            dataset_sha256=manifest['dataset_sha256']))
    plan_path = 'examples/self-run/plan.json'
    if (root / plan_path).exists():
        # Owner-run pilot: plotted faded on the DeepSWE Python board, never ranked or pooled.
        raw = (root / plan_path).read_bytes()
        plan = json.loads(raw)
        planned = sorted({c['tasks'] * plan['attempts'] for c in plan['configurations']})
        sources.append(dict(name='My runs · DeepSWE Python tasks', benchmark='self-run', language=plan['language'],
                            tasks=len(plan['tasks']), attempts_per_task=plan['attempts'],
                            population_per_model=f'{planned[0]}–{planned[-1]}' if len(planned) > 1 else planned[0],
                            active=False, self_run=True, board_url='models.html',
                            report_url=github + 'examples/self-run/README.md', manifest_url=github + plan_path,
                            manifest_sha256=hashlib.sha256(raw).hexdigest(), deepswe_commit=plan['deepswe_commit']))
    return sources


def label(agent):
    if agent.startswith('deepswe-'):
        return display_name(agent)
    if agent.startswith(hlb.PREFIX):
        return hlb.display_name(agent)
    if agent.startswith(multilingual.PREFIX):
        return multilingual.display_name(agent)
    short = PREFIX.sub('', agent)
    return NAMES.get(short, short)


def color_group(agent):
    """Harness comparison rows are colored by harness, with a short chart label (the model and effort)."""
    if agent.startswith(hlb.PREFIX):
        return dict(color_group=hlb.harness_name(agent), short_name=hlb.short_name(agent), **hlb.board_scores(agent))
    return {}


def company(agent):
    """Model developer, not the agent harness or hosting provider."""
    name = label(agent).lower()
    for prefixes, owner in (
        (('claude',), 'Anthropic'), (('gpt', 'o3', 'o4', 'o1'), 'OpenAI'),
        (('gemini',), 'Google'), (('deepseek',), 'DeepSeek'),
        (('qwen',), 'Alibaba'), (('grok',), 'xAI'), (('glm',), 'Z.ai'),
        (('kimi',), 'Moonshot AI'), (('minimax',), 'MiniMax'),
        (('llama', 'muse'), 'Meta'), (('devstral', 'mistral', 'codestral'), 'Mistral AI'),
        (('mimo',), 'Xiaomi'),
    ):
        if name.startswith(prefixes):
            return owner
    return 'Other'


# Developers whose model weights are generally published. Classification is by
# company() (plus gpt-oss), not by license text, size class or whether a given
# machine can run the weights. Unknown developers stay unclassified.
OPEN_WEIGHT_COMPANIES = {
    'Alibaba', 'DeepSeek', 'Meta', 'MiniMax', 'Mistral AI', 'Moonshot AI', 'Xiaomi', 'Z.ai',
}
CLOSED_WEIGHT_COMPANIES = {'Anthropic', 'Google', 'OpenAI', 'xAI'}
# API-only lines from open-weight developers (checked 2026-10-27): Meta's Muse Spark
# (Muse Spark Open is separate), Qwen Plus and hosted Qwen Flash (Flash-Next is the open one).
CLOSED_WEIGHT_LINES = re.compile(r'muse spark(?! open)|qwen[\d.]* plus|qwen[\d.]* flash(?!-next)')
# Lines whose weight status sources dispute: unclassified. Qwen3.8 Max hosted vs. a reported text-only release.
UNCLASSIFIED_LINES = re.compile(r'qwen[\d.]* max')


def open_weight(agent, company_name=None, name=None):
    """True if weights are generally published, False if they are API-only, else None.

    gpt-oss is the OpenAI exception; CLOSED_WEIGHT_LINES and UNCLASSIFIED_LINES override
    the developer. Unclassified developers (company 'Other') stay None so a view filter
    does not guess. This never changes rank or measurements.
    """
    text = (name or label(agent)).lower()
    if text.startswith('gpt-oss') or 'gpt-oss' in text:
        return True
    if CLOSED_WEIGHT_LINES.search(text):
        return False
    if UNCLASSIFIED_LINES.search(text):
        return None
    owner = company_name if company_name is not None else company(agent)
    if owner in OPEN_WEIGHT_COMPANIES:
        return True
    if owner in CLOSED_WEIGHT_COMPANIES:
        return False
    return None


def annotate_open_weight(models):
    """Set open_weight on each model dict from its display name and company."""
    for model in models:
        model['open_weight'] = open_weight(model['agent'], company_name=model.get('company'),
                                           name=model.get('name'))
    return models


GENERATION = re.compile(r'\d+(?:\.\d+)*')
# Model families whose tier/sub-line follows the version number (unlike 'Claude Opus 4.8').
POST_VERSION_TIERS = {
    'gemini': re.compile(r'[\s-]+(pro|flash)\b', re.I),
    'gpt-': re.compile(r'[\s-]+(astra|terra|luna|sol|codex)\b', re.I),
    'deepseek v': re.compile(r'[\s-]+(pro|flash)\b', re.I),
    'qwen': re.compile(r'[\s-]+(pro|flash|coder|max|plus)\b', re.I),
    'glm-': re.compile(r'[\s-]+(flash)\b', re.I),
}


def generation(name):
    """(model line, version) from a display name: 'Claude Opus 4.8 (max)' -> ('claude opus', (4, 8))."""
    match = GENERATION.search(name)
    if not match:
        return name.lower(), ()
    line = name[:match.start()].strip().lower()
    version = tuple(int(part) for part in match.group().split('.'))
    # Ignore any harness/release suffix ('· ...') so e.g. 'GPT-5.2 · Codex' stays in the base GPT line.
    after = name[match.end():].split('·', 1)[0]
    tier_re = POST_VERSION_TIERS.get(line)
    if tier_re and (tier := tier_re.match(after)):
        line = f'{line} {tier.group(1).lower()}'
    return line, version


def generation_ranks(names):
    """0 for the newest version of each model line, 1 for the next older version, and so on."""
    versions = {}
    for name in names:
        line, version = generation(name)
        versions.setdefault(line, set()).add(version)
    order = {line: sorted(found, reverse=True) for line, found in versions.items()}
    return {name: order[generation(name)[0]].index(generation(name)[1]) for name in names}


def newest_generation(names):
    """Names whose version is the highest of their model line (the text before the version)."""
    newest = {}
    for name in names:
        line, version = generation(name)
        newest[line] = max(newest.get(line, version), version)
    return {name for name in names if generation(name)[1] == newest[generation(name)[0]]}


def median(values):
    values = [v for v in values if v is not None]
    return statistics.median(values) if values else None


def bootstrap(board, draws, seed):
    """Paired task bootstrap over all tasks; unscored tasks enter at their lower and upper bounds.

    The CI runs from the 2.5% quantile of the resampled lower mean to the 97.5% quantile of the
    upper mean; the top share follows the midpoint. With point scores only this is the ordinary
    percentile bootstrap.
    """
    tasks = list(board[0]['tasks'])
    groups = {}
    for i, t in enumerate(tasks):  # items task#attempt of one task are resampled together
        groups.setdefault(t.split('#', 1)[0], []).append(i)
    # Gather numeric columns once. itemgetter performs each draw in C, and
    # fsum preserves the original fmean arithmetic even for repeated tasks.
    columns = {}
    for entry in board:
        lower = tuple(entry['tasks'][t]['lower'] for t in tasks)
        upper = tuple(entry['tasks'][t]['upper'] for t in tasks)
        columns[entry['agent']] = lower, None if lower == upper else upper
    groups = list(groups.values())
    rng = random.Random(seed)
    lows = {e['agent']: [] for e in board}
    highs = {e['agent']: [] for e in board}
    top = dict.fromkeys(lows, 0.0)
    for _ in range(draws):
        drawn = [t for g in rng.choices(groups, k=len(groups)) for t in g]
        get = itemgetter(*drawn)
        n = len(drawn)
        low, high = {}, {}
        for agent, (lower, upper) in columns.items():
            low[agent] = fsum(get(lower)) / n if n > 1 else float(get(lower))
            high[agent] = low[agent] if upper is None else (fsum(get(upper)) / n if n > 1 else float(get(upper)))
        mid = {a: low[a] + high[a] for a in low}
        best = max(mid.values())
        winners = [a for a, v in mid.items() if abs(v - best) < 1e-12]
        for agent in low:
            lows[agent].append(low[agent])
            highs[agent].append(high[agent])
            top[agent] += (agent in winners) / len(winners)
    return len(tasks), {a: dict(ci=[quantile(lows[a], 0.025), quantile(highs[a], 0.975)], top=top[a] / draws)
                        for a in lows}


# A task enters a same-task comparison only when at least this many other models solved and measured it.
SAME_TASK_MIN_MODELS = 3
# Below this many shared tasks no interval is given: a bootstrap over 2-4 tasks is overconfident.
SAME_TASK_MIN_INTERVAL = 5
# A model is ranked only with at least this many shared tasks, or half the page's tasks if that is fewer.
SAME_TASK_MIN_RANK = 15


def min_rank_tasks(page_tasks):
    return min(SAME_TASK_MIN_RANK, -(-page_tasks // 2))


def solved_by_task(records):
    """Per base task (DeepSWE attempts pooled): mean net units and complexity over solved, measured, in-scope attempts."""
    tasks = {}
    for r in records:
        if r['resolved'] and measured(r) and r['metrics'].get('mode') == 'full_file' and not out_of_scope(r['metrics']):
            tasks.setdefault(r['task_id'].split('#', 1)[0], []).append(
                (r['metrics']['net_units'], r['metrics'].get('complexity_delta')))
    return {t: (statistics.fmean(n for n, _ in v),
                None if any(c is None for _, c in v) else statistics.fmean(c for _, c in v)) for t, v in tasks.items()}


def typical_by_task(per_model):
    """Per task: (net sum, complexity sum or None, model count) over every ranked model that solved and measured it."""
    sums = {}
    for tasks in per_model.values():
        for t, (net, cx) in tasks.items():
            total = sums.setdefault(t, [0.0, 0.0, 0])
            total[0] += net
            total[1] = None if cx is None or total[1] is None else total[1] + cx
            total[2] += 1
    return sums


def same_task_pairs(own, typical, k, leave_out=True):
    """(own per-task mean, other models' per-task mean) over tasks at least SAME_TASK_MIN_MODELS others solved;
    k = 0 for net units, 1 for complexity."""
    pairs = []
    for t, values in own.items():
        total = typical.get(t)
        if values[k] is None or not total or total[k] is None:
            continue
        others = total[2] - leave_out
        if others >= SAME_TASK_MIN_MODELS:
            pairs.append((values[k], (total[k] - values[k] * leave_out) / others))
    return pairs


def ranked_peers(per_model, minimum):
    """Eligible peer models and their per-task baseline sums (fixed point, docs/method.md).

    Only models with at least ``minimum`` shared tasks and a positive peer denominator stay in
    the comparison baseline, so unranked/ineligible setups never shift ranked peers' ratios.
    """
    eligible = set(per_model)
    while True:
        typical = typical_by_task({a: per_model[a] for a in per_model if a in eligible})  # stable float sums
        next_eligible = set()
        for agent in eligible:
            pairs = same_task_pairs(per_model[agent], typical, 0, leave_out=True)
            if len(pairs) >= minimum and sum(b for _, b in pairs) > 0:
                next_eligible.add(agent)
        if next_eligible == eligible:
            return eligible, typical
        eligible = next_eligible


def same_task(own, typical, seed, leave_out=True, *, intervals=True):
    """Code a model wrote relative to the other models on the same solved tasks (1 = the same as them).

    Ratio of sums over the shared tasks: the model's own per-task means over the other models' per-task
    means, so a model that only solved small tasks is compared on those small tasks. Big tasks weigh more
    and a task with a near-zero typical patch cannot blow the ratio up. The interval is a percentile
    bootstrap over shared tasks."""
    out = {}
    for k, key in ((0, 'net'), (1, 'complexity')):
        pairs = same_task_pairs(own, typical, k, leave_out)
        denominator = sum(b for _, b in pairs)
        ratio = sum(a for a, _ in pairs) / denominator if pairs and denominator > 0 else None
        interval = None
        if intervals and ratio is not None and len(pairs) >= SAME_TASK_MIN_INTERVAL:
            rng, draws = random.Random(f'{seed}:{key}'), []
            for _ in range(1000):
                drawn = rng.choices(pairs, k=len(pairs))
                d = sum(b for _, b in drawn)
                if d > 0:
                    draws.append(sum(a for a, _ in drawn) / d)
            if draws:
                interval = [round(quantile(draws, 0.025), 3), round(quantile(draws, 0.975), 3)]
        out[f'same_task_{key}'] = None if ratio is None else round(ratio, 3)
        out[f'same_task_{key}_ci'] = interval
        out[f'same_task_{key}_tasks'] = len(pairs)
    return out


def human_by_task(records):
    """Per base task: net units of the benchmark's human reference fix, measured like model patches (in scope only)."""
    tasks = {}
    for r in records:
        h = r.get('human_metrics')
        if h and h.get('mode') == 'full_file' and h.get('net_units') is not None and not out_of_scope(h):
            tasks[r['task_id'].split('#', 1)[0]] = h['net_units']
    return tasks


def human_pairs(own, human):
    """(own per-task solved net mean, human fix net units) over the solved tasks with a measured human fix."""
    return [(values[0], human[t]) for t, values in own.items() if t in human]


def human_task(own, human, seed, *, intervals=True):
    """Net units a model added relative to the human fix on the same solved tasks (1 = the same as the human).

    Ratio of sums like same_task, so a human fix with net ≈ 0 (many delete or replace code) cannot blow it up.
    This sets rank on boards with human references."""
    pairs = human_pairs(own, human)
    denominator = sum(b for _, b in pairs)
    ratio = sum(a for a, _ in pairs) / denominator if pairs and denominator > 0 else None
    interval = None
    if intervals and ratio is not None and len(pairs) >= SAME_TASK_MIN_INTERVAL:
        rng, draws = random.Random(f'{seed}:human'), []
        for _ in range(1000):
            drawn = rng.choices(pairs, k=len(pairs))
            d = sum(b for _, b in drawn)
            if d > 0:
                draws.append(sum(a for a, _ in drawn) / d)
        if draws:
            interval = [round(quantile(draws, 0.025), 3), round(quantile(draws, 0.975), 3)]
    return dict(human_task_net=None if ratio is None else round(ratio, 3), human_task_net_ci=interval,
                human_task_net_tasks=len(pairs))


def reference_panel(per_model, human):
    """Align successful task means to a stable, language-local reference order."""
    tasks = sorted(human)
    return dict(tasks=tasks, human=[human[t] for t in tasks],
                net={a: [own[t][0] if t in own else None for t in tasks] for a, own in per_model.items()})


def human_rank_ranges(models, panels, seed, draws=1000):
    """Resample the same tasks for every setup, keeping the originally ranked cohort fixed."""
    ranked = [m for m in models if not (m.get('few_tasks') or m.get('partial'))
              and m.get('human_task_net') is not None]
    if len(ranked) < 2 or min(m['human_task_net_tasks'] for m in ranked) < SAME_TASK_MIN_INTERVAL:
        return
    rng = random.Random(f'{seed}:joint-rank')
    ranks = [[] for _ in ranked]
    # Precompute sparse triples. An unmeasured success is never a zero.
    strata = []
    for panel in panels:
        h = panel['human']
        rows = [[(i, a, h[i]) for i, a in enumerate(panel['net'].get(m['agent'], [])) if a is not None]
                for m in ranked]
        strata.append((len(h), [row if sum(b for _, _, b in row) > 0 else [] for row in rows]))
    for _ in range(draws):
        totals, counts = [0.] * len(ranked), [0] * len(ranked)
        for size, rows in strata:
            weights = [0] * size
            for i in rng.choices(range(size), k=size):
                weights[i] += 1
            for j, row in enumerate(rows):
                n = a = b = 0
                for i, x, y in row:
                    w = weights[i]
                    n += w
                    a += w * x
                    b += w * y
                if b > 0:
                    totals[j] += n * a / b
                    counts[j] += n
        if not all(counts):
            continue
        ratios = [round(a / n, 3) for a, n in zip(totals, counts)]
        positions = {x: i for i, x in reversed(list(enumerate(sorted(ratios), 1)))}
        for history, x in zip(ranks, ratios):
            history.append(positions[x])
    for m, history in zip(ranked, ranks):
        if len(history) >= .95 * draws:
            history.sort()
            m['human_rank_range'] = [history[int(q * (len(history) - 1))] for q in (.025, .975)]


def build(panel, records, draws=2000, seed=42, *, include_intervals=True):
    # Archived score diagnostics only; footprint means below determine the published order.
    board = sorted(score_records(panel, records),
                   key=lambda e: -(e['score'] if e['score'] is not None else (e['lower'] + e['upper']) / 2))
    bounded = panel.get('calibration_policy') == UNCALIBRATED
    groups = {}
    for r in records:
        groups.setdefault(r['agent'], {})[r['task_id']] = r
    task_urls = {}
    for r in records:
        url = r.get('provenance', {}).get('task_url')
        if url:
            if r['task_id'] in task_urls and task_urls[r['task_id']] != url:
                raise ValueError(f"conflicting task URLs: {r['task_id']}")
            task_urls[r['task_id']] = url
    # Combined boards resample their own ratios and never use single-language intervals.
    if include_intervals:
        common, intervals = bootstrap(board, draws, seed)
    else:
        common, intervals = len(panel['tasks']), {}
    population_tasks = set(panel['tasks']) | {t for group in groups.values() for t in group}
    models = []
    for entry in board:
        group = groups[entry['agent']]
        ok = [group[t] for t, value in entry['tasks'].items() if value['status'] == 'resolved']
        statuses = [t['status'] for t in entry['tasks'].values()]
        solved_scores = [t['score'] for t in entry['tasks'].values() if t['status'] == 'resolved']
        solved_metrics = [r['metrics'] for r in ok]
        # Footprints do not depend on reference coverage; the rank uses the solved subset below.
        footprint_records = [r for r in group.values() if measured(r)
                             and r['metrics'].get('mode') == 'full_file'
                             and not out_of_scope(r['metrics'])]
        measured_metrics = [r['metrics'] for r in footprint_records]
        solved_footprints = [r['metrics']['net_units'] for r in footprint_records if r['resolved']]
        # Upstream totals count attempt slots, not unique base task IDs (e.g. DeepSWE repeats).
        reported_solved = [r['published_resolved_count'] for r in group.values()
                           if r.get('published_resolved_count') is not None]
        upstream_solved = max(reported_solved) if reported_solved else sum(r['resolved'] for r in group.values())
        # Failure penalty from the failures that could be measured; complete only when nothing is unscored.
        known_penalty = -sum(t['score'] for t in entry['tasks'].values()
                             if t['status'] == 'failed' and t['score'] is not None) / len(entry['tasks'])
        models.append(dict(
            agent=entry['agent'], name=label(entry['agent']), company=company(entry['agent']), score=entry['score'],
            **color_group(entry['agent']),
            footprint_population_count=max(len(population_tasks), max((r.get('benchmark_tasks', len(population_tasks))
                                                           for r in group.values()), default=len(population_tasks))),
            measured_attempts=len(measured_metrics),
            measured_net_mean=statistics.fmean(m['net_units'] for m in measured_metrics) if measured_metrics else None,
            # Same measured, in-scope population restricted to upstream-solved attempts.
            measured_solved_attempts=len(solved_footprints),
            upstream_solved_attempts=upstream_solved,
            measured_solved_churn_mean=statistics.fmean(r['metrics']['churn'] for r in footprint_records
                                                       if r['resolved']) if solved_footprints else None,
            measured_solved_net_mean=statistics.fmean(solved_footprints) if solved_footprints else None,
            measured_solved_complexity_mean=mean_complexity(r for r in footprint_records if r['resolved']),
            measured_churn_mean=statistics.fmean(m['churn'] for m in measured_metrics) if measured_metrics else None,
            lower=entry['lower'], upper=entry['upper'], ci=intervals[entry['agent']]['ci'] if include_intervals else None,
            top=intervals[entry['agent']]['top'] if include_intervals else None,
            success_credit=entry['success_credit'], failure_penalty=entry['failure_penalty'],
            known_failure_penalty=known_penalty,
            solved_mean=statistics.fmean(solved_scores) if solved_scores else None,
            solved_net_mean=statistics.fmean(m['net_units'] for m in solved_metrics) if solved_metrics else None,
            solved_churn_mean=statistics.fmean(m['churn'] for m in solved_metrics) if solved_metrics else None,
            resolve_rate=entry['published_resolve_rate'],
            solved=statuses.count('resolved'), failed=statuses.count('failed'),
            unscored=sum(t['score'] is None for t in entry['tasks'].values()),
            net_units=median(r['metrics']['net_units'] for r in ok),
            churn=median(r['metrics']['churn'] for r in ok),
            token_churn=median(r['metrics'].get('token_churn') for r in ok),
            human_ratio=median(r.get('model_human_ratio') for r in ok)))
    # Task difficulty: each model is compared with the other ranked models on the tasks it solved.
    minimum = min_rank_tasks(len({cluster(t) for t in panel['tasks']}))
    per_model = {m['agent']: solved_by_task(groups[m['agent']].values()) for m in models}
    eligible_peers, typical = ranked_peers(per_model, minimum)
    human_net = human_by_task(records)
    for m in models:
        m.update(same_task(per_model[m['agent']], typical, f"{seed}:{m['agent']}",
                           leave_out=m['agent'] in eligible_peers, intervals=include_intervals))
        if human_net:
            m.update(human_task(per_model[m['agent']], human_net, f"{seed}:{m['agent']}", intervals=include_intervals))
    # Align the minimum-task gate with the active ranking metric (human-fix ratio when present, else peer ratio).
    has_human = any(m.get('human_task_net') is not None for m in models)
    rank_field = 'human_task_net' if has_human else 'same_task_net'
    rank_tasks_field = f'{rank_field}_tasks'
    # Too few comparable tasks to rank: listed after the ranked models, like partial models on combined pages.
    for m in models:
        if m['measured_solved_net_mean'] is not None and m.get(rank_tasks_field, 0) < minimum:
            m['few_tasks'] = True
    # Rank order: active ratio (human-fix or peer), then plain solved mean; unranked/unmeasured models last.
    models.sort(key=lambda m: (m['measured_solved_net_mean'] is None, m.get('few_tasks', False),
                               m.get(rank_field) is None, m.get(rank_field) or 0,
                               m['measured_solved_net_mean'] or 0, m['name']))
    # Chart emphasis only: older generations and their labels are slightly lighter; rank ignores this.
    newest = newest_generation([m['name'] for m in models])
    ranks = generation_ranks([m['name'] for m in models])
    for m in models:
        m['latest'] = m['name'] in newest
        # The chart shows each line's newest plotted generation and reveals older ones on hover.
        m['line'], m['generation_rank'] = generation(m['name'])[0], ranks[m['name']]
    attach_release_dates(models)
    annotate_open_weight(models)
    order = [m['agent'] for m in models]
    scored_by_agent = {entry['agent']: entry['tasks'] for entry in board}
    tasks = []
    for task in panel['tasks']:
        cells = []
        human = None
        for agent in order:
            r = groups[agent].get(task)
            scored = scored_by_agent[agent][task]
            m = (r or {}).get('metrics') or {}
            if r and r.get('human_metrics'):
                human = r['human_metrics']['churn']
            cell = [scored['status'][0] if scored['status'] != 'uncalibrated' else 'c',
                    m.get('net_units'), m.get('churn'),
                    None if scored['score'] is None else round(scored['score'], 1),
                    scored['lower'], scored['upper']]
            if bounded:
                cell.append('r' if r and r['resolved'] else
                            'f' if r and r.get('evaluation_result') == 'failed' else 'u')
            cells.append(cell)
        tasks.append([task, human, cells])
    footprint_tasks = []
    scored_tasks = {row[0]: row for row in tasks}
    for task in sorted(population_tasks):
        cells = []
        for index, agent in enumerate(order):
            r = groups[agent].get(task)
            eligible = bool(r and measured(r) and r['metrics'].get('mode') == 'full_file'
                            and not out_of_scope(r['metrics']))
            cell = list(scored_tasks[task][2][index]) if task in scored_tasks else ['u', None, None, None, None, None]
            while len(cell) < 7:
                cell.append(None)
            categories = set((r or {}).get('published_result_categories', []))
            cell[6] = ('r' if r and r['resolved'] else 'f' if r and
                       (r.get('evaluation_result') == 'failed' or
                        (categories & {'unresolved', 'failed', 'not_resolved'} and 'no_logs' not in categories)) else 'u')
            if eligible:
                cell[1:3] = [r['metrics']['net_units'], r['metrics']['churn']]
            cell.append(eligible)
            cell.append(r['metrics'].get('complexity_delta') if eligible else None)
            cells.append(cell)
        footprint_tasks.append([task, (scored_tasks.get(task) or [None, None])[1], cells])
    # Pooled panels label references agent#attempt; count models, not attempts.
    if has_human and include_intervals:
        human_rank_ranges(models, [reference_panel(per_model, human_net)], seed)
    references = {r['agent'].split('#', 1)[0] for refs in panel['tasks'].values() for r in refs}
    versions = sorted({m.group(1) for a in order if (m := VERSION_OF.match(a))},
                      key=lambda v: tuple(int(x) for x in v[1:].split('.')))
    # Verified rows not run with mini-SWE-agent (their label names the agent).
    other_harness = [label(a) for a in order if not VERSION_OF.match(a)] if versions else []
    return dict(**(dict(calibration_policy=UNCALIBRATED,
                        uncalibrated_tasks=[t for t, refs in panel['tasks'].items() if not refs]) if bounded else {}),
                measurement_track=panel.get('measurement_track'),
                ranking_metric='human-task-net-ratio-v1' if has_human else 'same-task-net-ratio-v1',
                footprint_tasks=footprint_tasks, min_rank_tasks=minimum,
                # Typical solved patch per task: mean net units, mean complexity, number of models.
                task_typical={t: [round(net / n, 1), None if cx is None else round(cx / n, 1), n]
                              for t, (net, cx, n) in sorted(typical.items())},
                **(dict(task_human=dict(sorted(human_net.items()))) if human_net else {}),
                **(dict(task_urls=task_urls) if task_urls else {}),
                score_version=VERSION, panel=panel['name'], references=len(references), harness=versions, other_harness=other_harness, analyzer_version=panel['analyzer_version'],
                python_version=panel['python_version'], task_count=len(panel['tasks']),
                population_count=max(len(footprint_tasks), max((r.get('benchmark_tasks', len(footprint_tasks)) for r in records),
                                     default=len(footprint_tasks))),
                excluded_tasks=sorted({r['task_id'] for r in records} - panel['tasks'].keys()),
                bootstrap_tasks=common, draws=draws, models=models, tasks=tasks)


LANGUAGE_NAMES = {'python': 'Python', 'javascript': 'JavaScript', 'typescript': 'TypeScript', 'go': 'Go', 'php': 'PHP'}


def usable_language_pairs(pairs_by_language):
    """Languages with at least one shared task pair and a positive comparison denominator."""
    return {lang: p for lang, p in pairs_by_language.items() if p and sum(b for _, b in p) > 0}


def merged_ratio(pairs_by_language):
    """Each language's ratio of sums, averaged with its shared-task count as the weight; None without a usable language.

    Units are counted differently per language, so totals are never added across languages; only the
    unitless ratios are. A plain weighted mean (not a geometric one) stays defined for negative ratios."""
    usable = usable_language_pairs(pairs_by_language)
    ratios = [(sum(a for a, _ in p) / sum(b for _, b in p), len(p)) for p in usable.values()]
    weight = sum(n for _, n in ratios)
    return sum(r * n for r, n in ratios) / weight if weight else None


def build_merged(boards, draws=2000, seed=42):
    """DeepSWE across languages: each model's same-task ratio on every language board, combined by merged_ratio.

    boards: (language, panel, records) per language board. Every ratio is the one its own board ranks by;
    the interval resamples tasks within each language. A model missing from some language boards is shown
    with the languages it has but not ranked (partial). Self-runs (Python only) are compared with the
    Python board's typical patches (self_run_typical)."""
    languages, models, self_run_typical = [], {}, {}
    panels = {}
    for language, panel, records in boards:
        board = build(panel, records, draws=draws, seed=seed, include_intervals=False)
        groups = {}
        for r in records:
            groups.setdefault(r['agent'], []).append(r)
        per_model = {m['agent']: solved_by_task(groups[m['agent']]) for m in board['models']}
        lang_min = min_rank_tasks(len({cluster(t) for t in panel['tasks']}))
        eligible_peers, typical = ranked_peers(per_model, lang_min)
        human = human_by_task(records)
        if human:
            panels[language] = reference_panel(per_model, human)
        if language == 'python':
            self_run_typical = board['task_typical']
        tasks = len({row[0].split('#', 1)[0] for row in board['footprint_tasks']})
        languages.append(dict(key=language, name=LANGUAGE_NAMES.get(language, language), tasks=tasks,
                              attempts=board['population_count'] // tasks, models=len(board['models'])))
        for m in board['models']:
            entry = models.setdefault(m['agent'], dict(
                agent=m['agent'], name=m['name'], company=m['company'], **color_group(m['agent']), languages={}, pairs=({}, {}, {}),
                upstream_solved_attempts=0, measured_solved_attempts=0, footprint_population_count=0))
            for k in (0, 1):
                entry['pairs'][k][language] = same_task_pairs(per_model[m['agent']], typical, k,
                                                              leave_out=m['agent'] in eligible_peers)
            if human:
                entry['pairs'][2][language] = human_pairs(per_model[m['agent']], human)
            entry['languages'][language] = dict(net=m['same_task_net'], net_tasks=m['same_task_net_tasks'], human=m.get('human_task_net'),
                                                human_tasks=m.get('human_task_net_tasks'),
                                                complexity=m['same_task_complexity'])
            entry['upstream_solved_attempts'] += m['upstream_solved_attempts']
            entry['measured_solved_attempts'] += m['measured_solved_attempts']
            entry['footprint_population_count'] += m['footprint_population_count']
    for m in models.values():
        pairs = m.pop('pairs')
        m['resolve_rate'] = m['upstream_solved_attempts'] / m['footprint_population_count']
        # Human fix: the same per-language combination, over languages whose board measured human fixes.
        for k, key in ((0, 'net'), (1, 'complexity'), (2, 'human')):
            if k == 2 and not pairs[2]:
                continue
            usable = usable_language_pairs(pairs[k])
            ratio, interval, count = merged_ratio(usable), None, sum(map(len, usable.values()))
            if ratio is not None and count >= SAME_TASK_MIN_INTERVAL:
                rng, values = random.Random(f"{seed}:{m['agent']}:{key}"), []
                for _ in range(1000):
                    value = merged_ratio({lang: rng.choices(p, k=len(p)) for lang, p in usable.items()})
                    if value is not None:
                        values.append(value)
                if values:
                    interval = [round(quantile(values, 0.025), 3), round(quantile(values, 0.975), 3)]
            field = 'human_task_net' if k == 2 else f'same_task_{key}'
            m[field] = None if ratio is None else round(ratio, 3)
            m[f'{field}_ci'] = interval
            m[f'{field}_tasks'] = count
    has_human = any(m.get('human_task_net') is not None for m in models.values())
    rank_field = 'human_task_net' if has_human else 'same_task_net'
    rank_tasks_field = f'{rank_field}_tasks'
    minimum = min_rank_tasks(sum(lang['tasks'] for lang in languages))
    for m in models.values():
        if len(m['languages']) < len(languages):
            m['partial'] = True
        elif m['measured_solved_attempts'] > 0 and m.get(rank_tasks_field, 0) < minimum:
            m['few_tasks'] = True
    ordered = sorted(models.values(), key=lambda m: (m.get('partial', False), m.get('few_tasks', False),
                                                     m.get(rank_field) is None, m.get(rank_field) or 0, m['name']))
    newest = newest_generation([m['name'] for m in ordered])
    ranks = generation_ranks([m['name'] for m in ordered])
    for m in ordered:
        m['latest'] = m['name'] in newest
        # The chart shows each line's newest plotted generation and reveals older ones on hover.
        m['line'], m['generation_rank'] = generation(m['name'])[0], ranks[m['name']]
    attach_release_dates(ordered)
    annotate_open_weight(ordered)
    if has_human:
        human_rank_ranges(ordered, panels.values(), seed)
    return dict(merged=dict(languages=languages),
                **(dict(matched_panels=panels) if panels and all(m.get('color_group') for m in ordered) else {}),
                ranking_metric='human-task-net-ratio-merged-v1' if has_human else 'same-task-net-ratio-merged-v1',
                min_rank_tasks=min_rank_tasks(sum(lang['tasks'] for lang in languages)),
                footprint_tasks=[], task_typical={}, models=ordered, self_run_typical=self_run_typical,
                task_count=sum(lang['tasks'] for lang in languages),
                population_count=sum(lang['tasks'] * lang['attempts'] for lang in languages))


SELF_RUN_MODELS = {'gpt-6-luna': 'GPT-6 Luna', 'gpt-6-sol': 'GPT-6 Sol', 'gpt-6.1-sol': 'GPT-6.1 Sol',
                   'gpt-6-astra': 'GPT-6 Astra', 'gpt-5.6-sol': 'GPT-5.6 Sol', 'claude-haiku-5-5': 'Claude Haiku 5.5',
                   'claude-sonnet-5-5': 'Claude Sonnet 5.5', 'claude-opus-5-5': 'Claude Opus 5.5',
                   'claude-sonnet-5': 'Claude Sonnet 5'}
HARNESSES = {'pi': 'pi', 'codex': 'Codex', 'claude-code': 'Claude Code'}


def mean_complexity(records):
    values = [r['metrics'].get('complexity_delta') for r in records]
    return statistics.fmean(values) if values and None not in values else None


def self_run_models(records, task_typical=None):
    """Unranked owner-run and contributed configurations, summarised like measured board models.

    Contributed runs (provenance.contributor) follow the same plan, measurement and grading as the owner's
    and are labelled with the contributor's handle.

    Self-graded configurations (every record has an outcome from examples/self-run/grade.py) also get
    Solved and the solved-only mean; ungraded ones leave both empty."""
    groups = {}
    for r in records:
        if not r.get('self_run'):
            raise ValueError(f"{r['agent']}: not a self-run record")
        groups.setdefault(r['agent'], []).append(r)
    models = []
    for agent, group in sorted(groups.items()):
        provenance = group[0]['provenance']
        eligible = [r for r in group if measured(r) and r['metrics'].get('mode') == 'full_file'
                    and not out_of_scope(r['metrics'])]
        graded = all(r['evaluation_result'] != 'not_graded' for r in group)
        solved = [r['metrics'] for r in eligible if r['resolved']] if graded else []
        eligible = [r['metrics'] for r in eligible]
        name = f"{SELF_RUN_MODELS.get(provenance['model'], provenance['model'])} ({provenance['reasoning_effort']})"
        contributor = provenance.get('contributor')
        models.append(dict(
            agent=agent, name=name + (f' · @{contributor}' if contributor else ''), company=company(name),
            self_run=True, latest=True, **({'contributor': contributor} if contributor else {}),
            harness=HARNESSES.get(provenance['harness'], provenance['harness']),
            tasks=len({r['task_id'].split('#', 1)[0] for r in group}), attempts=len(group),
            footprint_population_count=group[0]['benchmark_tasks'], measured_attempts=len(eligible),
            measured_net_mean=statistics.fmean(m['net_units'] for m in eligible) if eligible else None,
            measured_churn_mean=statistics.fmean(m['churn'] for m in eligible) if eligible else None,
            graded=graded, upstream_solved_attempts=sum(r['resolved'] for r in group) if graded else None,
            measured_solved_attempts=len(solved) if graded else None,
            measured_solved_net_mean=statistics.fmean(m['net_units'] for m in solved) if solved else None,
            measured_solved_churn_mean=statistics.fmean(m['churn'] for m in solved) if solved else None,
            measured_solved_complexity_mean=statistics.fmean(m['complexity_delta'] for m in solved)
            if solved and all(m.get('complexity_delta') is not None for m in solved) else None,
            resolve_rate=sum(r['resolved'] for r in group) / group[0]['benchmark_tasks'] if graded else None,
            # Compared with every ranked model on the same tasks (self-runs are not in the baseline).
            **same_task(solved_by_task(group) if graded else {},
                        {t: (net * n, None if cx is None else cx * n, n) for t, (net, cx, n) in (task_typical or {}).items()},
                        agent, leave_out=False),
            **(human_task(solved_by_task(group) if graded else {}, human, agent)
               if (human := human_by_task(group)) else {})))
    # The same model run through two harnesses (pi and Codex) is told apart by its harness.
    names = [m['name'] for m in models]
    for m in models:
        if names.count(m['name']) > 1:
            m['name'] += f" · {m['harness']}"
            m['alternative_harness'] = m['harness'] != 'Codex'  # the site shows Codex by default
    attach_release_dates(models)
    annotate_open_weight(models)
    return models


def add_rank_ranges(models, sensitivity):
    """Set each model's 95% bootstrap rank range from the stability analysis; None when it is missing."""
    boot = sensitivity['bootstrap']['models']
    for model in models:
        entry = boot.get(model['agent'])
        model['rank_range'] = list(entry['rank_ci_95']) if entry else None


def base_model_name(name):
    """Release identity ignores harness and reasoning effort."""
    return re.sub(r' \([^()]*\)$', '', name.split(' · ')[0]).strip()


def attach_release_dates(models):
    dates = json.loads(RELEASE_DATES.read_text())['dates']
    for model in models:
        value = dates.get(base_model_name(model.get('name', '')), {}).get('date')
        model['release_date'] = date.fromisoformat(value).isoformat() if value else None


def render(data, standalone=True, page_name=None):
    attach_release_dates(data.get('models', []) + data.get('self_run_models', []))
    # Logos for the color groups on this page (companies, or harnesses on the harness boards).
    icons = json.loads(ICONS.read_text())['icons']
    shown = {m.get('color_group') or m.get('company') for m in data.get('models', []) + data.get('self_run_models', [])}
    data = dict(data, icons={g: dict(viewBox=i['viewBox'], paths=i['paths']) for g, i in sorted(icons.items()) if g in shown})
    # Escape '<' so no data string can close the embedding <script> element.
    payload = json.dumps(data, separators=(',', ':')).replace('<', '\\u003c')
    custom_js = CUSTOM_JS.read_text()
    matched_js = TEMPLATE.with_name('matched.cjs').read_text() if data.get('matched_panels') else ''
    language = (data.get('measurement_track') or {}).get('language') or 'python'
    language_name = 'all languages' if data.get('merged') else LANGUAGE_NAMES.get(language, language)
    bench = data.get('benchmark') or {}
    benchmark_name = bench.get('name', 'SWE-bench Verified')
    title = f'Parsimony: {benchmark_name}' + ('' if data.get('merged') else f' · {language_name}')
    stem = Path(page_name).stem if page_name else None
    if stem == 'index':  # the front page is the harness comparison: same models, different harnesses
        title = 'Parsimony: which AI coding harness changes the least code?'
    elif stem == 'models':
        title = 'Parsimony: which AI coding model changes the least code?'
    url = SITE_URL + ('/' if stem in (None, 'index') else f'/{stem}')
    page = (TEMPLATE.read_text().replace('__CUSTOM_BENCHMARK_JS__', custom_js)
            .replace('__MATCHED_JS__', matched_js)
            .replace('__DOCUMENT_TITLE__', escape(title))
            .replace('__PAGE_URL__', escape(url))
            .replace('__OG_IMAGE__', escape(f"{SITE_URL}/{bench.get('og_image', 'og.png?v=2026-12-02')}"))
            .replace('__OG_ALT__', escape(bench.get('og_alt', 'Scatterplot of AI models on DeepSWE Python tasks: net code units '
                                                   'added relative to other models on the same tasks, versus Artificial '
                                                   'Analysis Intelligence Index')))
            .replace('__PARSIMONY_DATA__', payload))
    head, body = page.split('<!-- BODY -->', 1)
    if standalone:
        page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                + head + '</head>\n<body>\n' + body + '\n</body>\n</html>\n')
    else:
        page = head + body
    return page


def attach_external(data, snapshot):
    """Attach a pinned Artificial Analysis snapshot to the models and self-runs; returns its metadata."""
    metadata = attach(data['models'], snapshot)
    # AA scores belong to the model and effort, not the harness: a Codex self-run uses its pi run's entry.
    configs = snapshot['configurations']
    aliases = {m['agent']: configs[pi] for m in data.get('self_run_models', [])
               if m['agent'] not in configs and (pi := m['agent'].replace('_codex_', '_pi_', 1)) in configs}
    attach(data.get('self_run_models', []), {**snapshot, 'configurations': {**configs, **aliases}})
    return metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panel', nargs='?')
    parser.add_argument('records', nargs='*')
    parser.add_argument('--merge', action='append', default=[], metavar='LANGUAGE=DIR',
                        help='combine DeepSWE language boards (DIR holds score-panel.json and model JSONL) '
                        'instead of building one board')
    parser.add_argument('--output', default='site/index.html')
    parser.add_argument('--data', help='also write the page data as JSON here')
    parser.add_argument('--sensitivity', help='sensitivity.json from parsimony.stability; adds rank ranges')
    parser.add_argument('--sensitivity-report', help='repository path of the published report when the '
                        'sensitivity input lives outside the repository (e.g. an external release asset)')
    parser.add_argument('--fragment', action='store_true', help='omit the <html>/<head> wrapper')
    parser.add_argument('--benchmark', choices=sorted(BENCHMARKS), default='verified')
    parser.add_argument('--nav', action='append', default=[], metavar='LABEL=URL', help='link to another board')
    parser.add_argument('--self-run', nargs='+', default=[], metavar='JSONL',
                        help='self-run results (examples/self-run/results); plotted faded, never ranked')
    parser.add_argument('--external', help='pinned Artificial Analysis snapshot from parsimony.external; adds axes only')
    parser.add_argument('--external-latest', help='a newer Artificial Analysis snapshot (e.g. a new Intelligence Index '
                        'version); its Intelligence Index becomes an extra axis beside --external\'s')
    args = parser.parse_args()
    if bool(args.merge) == bool(args.panel and args.records):
        parser.error('give either a panel and records or --merge boards')
    try:
        if args.merge:
            boards = []
            for item in args.merge:
                language, directory = item.split('=', 1)
                directory = Path(directory)
                boards.append((language, json.loads(storage.read_text(directory / 'score-panel.json')),
                               [r for path in sorted(directory.glob('*.jsonl*')) if path.name.removesuffix('.gz') != 'population.jsonl'
                                for r in read_jsonl(path)]))
            data = build_merged(boards)
        else:
            raw = storage.read_bytes(args.panel)
            data = build(json.loads(raw), [r for path in args.records for r in read_jsonl(path)])
            data['panel_sha256'] = hashlib.sha256(raw).hexdigest()
        data['benchmark'] = BENCHMARKS[args.benchmark]
        track = data.get('measurement_track') or {}
        data['sources'] = published_sources(args.benchmark, None if args.merge else track.get('language') or 'python')
        # 'GROUP|LABEL=URL' puts the link under its own switcher heading.
        data['nav'] = [dict(zip(('label', 'url'), item.split('=', 1))) for item in args.nav]
        for item in data['nav']:
            if '|' in item['label']:
                item['group'], item['label'] = item['label'].split('|', 1)
        for item in data['nav']:  # the board this page shows is highlighted in the switcher
            item['current'] = item['url'] == Path(args.output).name
        self_run_typical = data.pop('self_run_typical', None)
        if args.self_run:
            data['self_run_models'] = self_run_models([r for path in args.self_run for r in read_jsonl(path)],
                                                      self_run_typical or data['task_typical'])
            if args.merge:  # self-runs cover Python tasks only
                for m in data['self_run_models']:
                    m['languages'] = {'python': dict(net=m['same_task_net'], net_tasks=m['same_task_net_tasks'],
                                                     human=m.get('human_task_net'), human_tasks=m.get('human_task_net_tasks'),
                                                     complexity=m['same_task_complexity'])}
        if args.external:
            data['external'] = attach_external(data, json.loads(storage.read_text(args.external)))
        if args.external_latest:
            keys = ('aa_intelligence', 'aa_coding', 'aa_match', 'aa_name')
            everyone = data['models'] + data.get('self_run_models', [])
            kept = [{k: m.get(k) for k in keys} for m in everyone]
            data['external_latest'] = attach_external(data, json.loads(storage.read_text(args.external_latest)))
            for m, previous in zip(everyone, kept):  # only the newer Intelligence Index is added
                m['aa_intelligence_latest'] = m['aa_intelligence']
                m.update(previous)
        if args.sensitivity and not data['ranking_metric'].startswith('human-'):
            sensitivity = json.loads(storage.read_text(args.sensitivity))
            add_rank_ranges(data['models'], sensitivity)
            if sensitivity['bootstrap'].get('rank_policy'):
                data['rank_policy'] = sensitivity['bootstrap']['rank_policy']
            report = Path(args.sensitivity_report or Path(args.sensitivity).with_suffix('.md'))
            # Link only repository-relative reports; a local absolute path is never a GitHub URL.
            if not report.is_absolute() and '..' not in report.parts:
                data['sensitivity_url'] = f'https://github.com/La5u/Parsimony/blob/main/{report.as_posix()}'
        Path(args.output).write_text(render(data, not args.fragment, args.output))
        if args.data:
            Path(args.data).write_text(json.dumps(data, indent=1) + '\n')
        print(f'Wrote {args.output} (offline; no patch analysis)')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f'error: {exc}\n')


if __name__ == '__main__':
    main()
