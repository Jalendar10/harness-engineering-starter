#!/usr/bin/env python3
"""Dependency-free project bootstrap and bounded sequential agent loop (Python 3.10+)."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import uuid

VERSION = 1
MARKER = '<!-- reusable-harness -->'
REFERENCE = f'''\n{MARKER}
For goal-driven engineering, read `.harness/START.md` first.
Load detailed guidance from `docs/harness/INDEX.md` only when relevant.
Respect this project's instructions and the host's instruction hierarchy.
<!-- /reusable-harness -->\n'''
PACKET_FILES = ['AGENTS.md', 'CLAUDE.md', '.harness/START.md',
                '.harness/GOAL.md', '.harness/HANDOFF.md', 'docs/harness/PROJECT.md']


def stamp():
    return datetime.now(timezone.utc).isoformat()


def managed(root, relative):
    """Reject traversal and symlinks in managed paths, including dangling links."""
    rel = Path(relative)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError(f'Unsafe managed path: {relative}')
    current = root
    for part in rel.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f'Symlink not allowed for managed path: {current}')
    return current


def read(root, name):
    p = managed(root, name)
    return p.read_text(encoding='utf-8')


def write(root, name, text):
    p = managed(root, name)
    p.parent.mkdir(parents=True, exist_ok=True)
    temp = p.with_name(p.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        with temp.open('x', encoding='utf-8') as f:
            f.write(text)
        os.replace(temp, p)
    finally:
        temp.unlink(missing_ok=True)


def json_write(root, name, value):
    write(root, name, json.dumps(value, indent=2) + '\n')


@contextmanager
def lock(root):
    p = managed(root, '.harness/run.lock')
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise ValueError('Harness locked. Check the owning process before removing .harness/run.lock.')
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump({'pid': os.getpid(), 'started': stamp()}, f)
        yield
    finally:
        p.unlink(missing_ok=True)


def init(root, dry_run=False):
    source = Path(__file__).resolve().parent.parent
    templates = source / 'templates'
    if not templates.is_dir():
        raise ValueError('Bootstrap from the starter checkout, which contains templates/.')
    planned = {}
    for p in sorted(templates.rglob('*')):
        if p.is_file():
            planned[p.relative_to(templates).as_posix()] = p.read_text(encoding='utf-8')
    planned['HARNESS_ENGINEER.md'] = (source / 'HARNESS_ENGINEER.md').read_text(encoding='utf-8')
    planned['scripts/harness.py'] = Path(__file__).read_text(encoding='utf-8')
    planned['docs/harness/STARTER_LICENSE.txt'] = (source / 'LICENSE').read_text(encoding='utf-8')
    planned['docs/harness/THIRD_PARTY_NOTICES.md'] = (source / 'THIRD_PARTY_NOTICES.md').read_text(encoding='utf-8')
    # Validate all destinations before writing anything. Preserve existing content.
    for name in [*planned, 'AGENTS.md', 'CLAUDE.md']:
        p = managed(root, name)
        if p.exists() and not p.is_file():
            raise ValueError(f'Expected a file: {p}')
        for parent in p.parents:
            if parent == root:
                break
            if parent.exists() and not parent.is_dir():
                raise ValueError(f'Expected directory: {parent}')
    for name, content in planned.items():
        exists = managed(root, name).exists()
        print(('keep ' if exists else 'create ') + name)
        if not exists and not dry_run:
            write(root, name, content)
    for name in ['AGENTS.md', 'CLAUDE.md']:
        p = managed(root, name)
        old = p.read_text(encoding='utf-8') if p.exists() else ''
        if MARKER not in old:
            print('append reference ' + name)
            if not dry_run:
                write(root, name, old + REFERENCE)
    print('No dependencies installed or project commands executed.')


def load_config(root):
    c = json.loads(read(root, '.harness/config.json'))
    if c.get('version') != VERSION:
        raise ValueError('Unsupported config version.')
    limits = c.get('limits', {})
    for key in ['max_iterations', 'max_consecutive_failures', 'command_timeout_seconds',
                'run_timeout_seconds', 'context_max_bytes', 'log_max_bytes']:
        if type(limits.get(key)) is not int or limits[key] <= 0:
            raise ValueError(f'limits.{key} must be a positive integer.')
    if not isinstance(c.get('checks'), list):
        raise ValueError('checks must be a list.')
    return c


def argv_valid(argv):
    return isinstance(argv, list) and bool(argv) and all(isinstance(x, str) and x and '\x00' not in x for x in argv)


def load_goal(root):
    g = json.loads(read(root, '.harness/goal.json'))
    if not isinstance(g.get('title'), str) or not g['title'].strip():
        raise ValueError('Goal title must not be empty.')
    criteria = g.get('criteria')
    if not isinstance(criteria, list) or not criteria:
        raise ValueError('At least one acceptance criterion is required.')
    ids = []
    for x in criteria:
        if not isinstance(x, dict) or not isinstance(x.get('id'), str) or not x['id'] or not isinstance(x.get('text'), str) or not x['text'].strip():
            raise ValueError('Each criterion needs a nonempty id and text.')
        ids.append(x['id'])
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate criterion IDs.')
    return g


def validate_run(c, g):
    if not argv_valid(c.get('worker_argv')):
        raise ValueError('Configure worker_argv as a trusted command array accepting the prompt on stdin.')
    ids = {x['id'] for x in g['criteria']}
    covered, names = set(), set()
    for check in c['checks']:
        if not isinstance(check, dict) or not isinstance(check.get('name'), str) or not check['name'].strip() or check['name'] in names or not argv_valid(check.get('argv')):
            raise ValueError('Each check needs a unique name and nonempty argv array.')
        claims = check.get('criteria')
        if not isinstance(claims, list) or not claims or not all(isinstance(x, str) and x in ids for x in claims):
            raise ValueError('Each check must name valid goal criterion IDs.')
        covered.update(claims)
        names.add(check['name'])
    if covered != ids:
        raise ValueError('Checks must cover every criterion; missing: ' + ', '.join(sorted(ids-covered)))


def goal(root, title, criteria, replace):
    if not title.strip() or not criteria or any(not x.strip() for x in criteria):
        raise ValueError('Supply a nonempty title and at least one nonempty --accept.')
    load_config(root)
    with lock(root):
        old = managed(root, '.harness/goal.json')
        if old.exists():
            if not replace:
                raise ValueError('Goal already exists. Use --replace after reviewing the scope change.')
            prefix = '.harness/runs/archived-' + uuid.uuid4().hex
            for name in ['goal.json', 'GOAL.md', 'HANDOFF.md', 'QA_PLAN.md', 'state.json']:
                if managed(root, '.harness/' + name).exists():
                    write(root, prefix + '/' + name, read(root, '.harness/' + name))
        g = {'id': uuid.uuid4().hex, 'title': title, 'created_at': stamp(),
             'criteria': [{'id': f'A{i}', 'text': text} for i, text in enumerate(criteria, 1)]}
        json_write(root, '.harness/goal.json', g)
        write(root, '.harness/GOAL.md', '# Goal\n\n' + title + '\n\n## Acceptance criteria\n\n' +
              '\n'.join('- ' + x['id'] + ': ' + x['text'] for x in g['criteria']) +
              '\n\nAuthoritative contract: goal.json. Do not weaken criteria during a run.\n')
        write(root, '.harness/HANDOFF.md', '# Handoff\n\nNew goal: ' + title +
              '\n\nNo verified progress yet. Inspect the project, configure checks, and choose the first bounded work unit.\n')
        qa = ['# Task QA plan', 'Goal ID: ' + g['id'],
              'Authoritative acceptance: goal.json. Record evidence for the current artifact/revision. '
              'This worksheet is not an executable check or independent proof of completion.']
        for criterion in g['criteria']:
            qa.append('## ' + criterion['id'] + ': ' + criterion['text'] +
                      '\n\n- Scenario and preconditions: unconfigured'
                      '\n- Expected behavior: unconfigured'
                      '\n- Check command or reviewer: unconfigured'
                      '\n- Applicable quality requirements: identify from docs/harness/QUALITY.md'
                      '\n- Evidence path and tested revision: none'
                      '\n- Result: not verified')
        write(root, '.harness/QA_PLAN.md', '\n\n'.join(qa) + '\n')
        json_write(root, '.harness/state.json', {'goal_id': g['id'], 'status': 'ready', 'updated_at': stamp()})
        print('Created goal ' + g['id'] + '; configure checks covering ' + ', '.join(x['id'] for x in g['criteria']))


def packet(root, c, g, feedback=''):
    parts = ['# Harness iteration\nWork toward this goal within existing authorization. '
             'Use one bounded work unit, verify it, and update .harness/HANDOFF.md. '
             'Never alter config.json, goal.json, runner code, or acceptance checks to force a pass. '
             'Do not commit, publish, deploy, or contact others without authorization.\n',
             '## Authoritative goal\n' + json.dumps(g, indent=2)]
    for name in PACKET_FILES:
        p = managed(root, name)
        if p.exists():
            # Bound individual reads before constructing the packet.
            if p.stat().st_size > c['limits']['context_max_bytes']:
                raise ValueError(f'Context source too large: {name}; compact it explicitly.')
            parts.append(f'## {name}\n' + p.read_text(encoding='utf-8'))
    parts.append('## On-demand references\ndocs/harness/INDEX.md; HARNESS_ENGINEER.md; relevant source files.\n')
    if feedback:
        parts.append('## Previous verification\n' + feedback)
    text = '\n\n'.join(parts)
    size = len(text.encode('utf-8'))
    if size > c['limits']['context_max_bytes']:
        raise ValueError(f'Context packet is {size} bytes; limit is {c["limits"]["context_max_bytes"]}. Compact the handoff or project map.')
    return text


def terminate(p):
    if os.name == 'posix':
        try:
            os.killpg(p.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    else:
        p.terminate()
    try:
        p.wait(timeout=2)
    except subprocess.TimeoutExpired:
        p.kill()
        p.wait()
    if os.name == 'posix':
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass


def execute(root, argv, prompt_path, log_path, timeout, max_bytes):
    start = time.monotonic()
    with prompt_path.open('rb') as inp, log_path.open('xb') as out:
        p = subprocess.Popen(argv, cwd=root, stdin=inp, stdout=out, stderr=subprocess.STDOUT,
                             shell=False, start_new_session=(os.name == 'posix'))
        reason = None
        try:
            while p.poll() is None:
                if time.monotonic() - start >= timeout:
                    reason = 'timeout'
                    break
                if log_path.stat().st_size > max_bytes:
                    reason = 'log_limit'
                    break
                time.sleep(0.05)
            if reason:
                terminate(p)
            else:
                p.wait()
                if log_path.stat().st_size > max_bytes:
                    reason = 'log_limit'
        except BaseException:
            terminate(p)
            raise
        finally:
            # Reclaim children still in the session group even if the parent exited.
            if os.name == 'posix':
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
    return {'argv': argv, 'returncode': p.returncode, 'reason': reason,
            'elapsed_seconds': round(time.monotonic()-start, 3), 'log': log_path.relative_to(root).as_posix()}


def fingerprint(root):
    return {name: hashlib.sha256(read(root, name).encode()).hexdigest()
            for name in ['.harness/config.json', '.harness/goal.json', 'scripts/harness.py']}


def run(root, resume):
    if os.name != 'posix':
        raise ValueError('The runner currently requires POSIX process-group cleanup. Bootstrap/context work on other platforms.')
    with lock(root):
        c, g = load_config(root), load_goal(root)
        validate_run(c, g)
        state_path = managed(root, '.harness/state.json')
        old = json.loads(state_path.read_text()) if state_path.exists() else {}
        if old.get('status') == 'running' and not resume:
            raise ValueError('Previous run was interrupted. Reconcile side effects, then pass --resume-reconciled.')
        prefix = '.harness/runs/' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:8]
        folder = managed(root, prefix)
        folder.mkdir(parents=True)
        json_write(root, prefix + '/config.json', c)
        json_write(root, prefix + '/goal.json', g)
        frozen = fingerprint(root)
        state = {'goal_id': g['id'], 'status': 'running', 'run': prefix,
                 'started_at': stamp(), 'iteration': 0, 'results': []}
        deadline = time.monotonic() + c['limits']['run_timeout_seconds']
        feedback, failures = '', 0

        def save():
            state['updated_at'] = stamp()
            json_write(root, '.harness/state.json', state)
            json_write(root, prefix + '/result.json', state)

        def step(argv, name, prompt):
            remaining = deadline-time.monotonic()
            if remaining <= 0:
                raise TimeoutError('Total run time budget exhausted.')
            result = execute(root, argv, prompt, managed(root, prefix + '/' + name + '.log'),
                             min(remaining, c['limits']['command_timeout_seconds']), c['limits']['log_max_bytes'])
            state['results'].append(result)
            save()
            if result['reason'] == 'timeout' and time.monotonic() >= deadline:
                raise TimeoutError('Total run time budget exhausted; reconcile interrupted side effects.')
            if fingerprint(root) != frozen:
                raise ValueError('Goal, config, or runner changed during execution. Review changes before starting a new run.')
            return result

        save()
        try:
            for i in range(1, c['limits']['max_iterations']+1):
                if time.monotonic() >= deadline:
                    raise TimeoutError('Total run time budget exhausted.')
                state['iteration'] = i
                text = packet(root, c, g, feedback)
                prompt_name = prefix + f'/iteration-{i}.md'
                write(root, prompt_name, text)
                prompt = managed(root, prompt_name)
                state['packet_bytes'] = len(text.encode('utf-8'))
                save()
                print(f'Iteration {i}: worker', flush=True)
                result = step(c['worker_argv'], f'{i}-worker', prompt)
                if result['returncode'] != 0 or result['reason']:
                    state.update(status='blocked', detail='Worker failed or was interrupted; reconcile side effects before retrying.')
                    break
                outcomes = []
                for n, check in enumerate(c['checks'], 1):
                    print('Checking ' + check['name'], flush=True)
                    result = step(check['argv'], f'{i}-check-{n}', prompt)
                    outcomes.append((check['name'], result))
                    if result['reason']:
                        state.update(status='blocked', detail='Verification interrupted; reconcile side effects before retrying.')
                        break
                if state['status'] == 'blocked':
                    break
                if time.monotonic() >= deadline:
                    raise TimeoutError('Total run time budget exhausted.')
                if all(r['returncode'] == 0 for _, r in outcomes):
                    state.update(status='completed', detail='All configured acceptance checks passed. Semantic coverage depends on check quality.')
                    break
                failures += 1
                feedback = '\n'.join(f'{name}: exit={r["returncode"]}; evidence={r["log"]}' for name, r in outcomes)
                if failures >= c['limits']['max_consecutive_failures']:
                    state.update(status='blocked', detail='Consecutive verification failure limit reached. Diagnose before another run.')
                    break
            else:
                state.update(status='budget_exhausted', detail='Iteration budget exhausted.')
        except KeyboardInterrupt:
            state.update(status='cancelled', detail='Interrupted by user. Reconcile any partially completed writes.')
        except TimeoutError as e:
            state.update(status='budget_exhausted', detail=str(e))
        except (OSError, ValueError) as e:
            state.update(status='blocked', detail=str(e))
        finally:
            save()
        print(json.dumps(state, indent=2))
        return 0 if state['status'] == 'completed' else 2


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.', help='Target project root (default: current directory)')
    sub = p.add_subparsers(dest='command', required=True)
    init_p = sub.add_parser('init', help='Generate project files without replacing existing files')
    init_p.add_argument('--dry-run', action='store_true')
    goal_p = sub.add_parser('goal', help='Record an outcome and acceptance criteria')
    goal_p.add_argument('--title', required=True)
    goal_p.add_argument('--accept', action='append', required=True)
    goal_p.add_argument('--replace', action='store_true', help='Archive the previous goal and explicitly replace it')
    sub.add_parser('context', help='Print the bounded startup packet')
    sub.add_parser('check', help='Validate configuration and criterion coverage without executing commands')
    sub.add_parser('status', help='Print persisted run status')
    run_p = sub.add_parser('run', help='Execute configured worker/check commands within limits')
    run_p.add_argument('--resume-reconciled', action='store_true')
    args = p.parse_args()
    root = Path(args.root).expanduser().resolve()
    try:
        if args.command == 'init':
            init(root, args.dry_run)
        elif args.command == 'goal':
            goal(root, args.title, args.accept, args.replace)
        elif args.command == 'status':
            print(read(root, '.harness/state.json'))
        elif args.command in ('context', 'check'):
            c, g = load_config(root), load_goal(root)
            if args.command == 'check':
                validate_run(c, g)
            text = packet(root, c, g)
            print(f'Packet: {len(text.encode())} bytes; approximately {len(text)//4} tokens (heuristic only).', file=sys.stderr)
            print(text if args.command == 'context' else 'Configuration and acceptance coverage valid; no commands executed.')
        elif args.command == 'run':
            return run(root, args.resume_reconciled)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print('Error: ' + str(e), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
