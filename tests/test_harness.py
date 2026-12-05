import importlib.util
import json
from pathlib import Path
import subprocess
import signal
import time
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
SCRIPT = SOURCE / 'scripts/harness.py'
spec = importlib.util.spec_from_file_location('harness', SCRIPT)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'project with spaces'
        self.cli('init')

    def cli(self, *args, expected=0):
        result = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root), *args],
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def configure(self, worker='pass', check='pass', **limits):
        self.cli('goal', '--title', 'Demonstrate behavior', '--accept', 'Expected behavior exists')
        c = json.loads((self.root / '.harness/config.json').read_text())
        c['worker_argv'] = [sys.executable, '-c', worker]
        c['checks'] = [{'name': 'behavior', 'argv': [sys.executable, '-c', check], 'criteria': ['A1']}]
        c['limits'].update(limits)
        self.config(c)
        return c

    def config(self, c):
        (self.root / '.harness/config.json').write_text(json.dumps(c))

    def state(self):
        return json.loads((self.root / '.harness/state.json').read_text())

    def test_init_idempotent_preserves_existing(self):
        p = self.root / 'docs/harness/PROJECT.md'
        p.write_text('User project map\n')
        a = self.root / 'AGENTS.md'
        a.write_text('User instructions\n' + a.read_text())
        before = {f.relative_to(self.root): f.read_bytes() for f in self.root.rglob('*') if f.is_file()}
        self.cli('init')
        after = {f.relative_to(self.root): f.read_bytes() for f in self.root.rglob('*') if f.is_file()}
        self.assertEqual(before, after)

    def test_goal_creates_and_resets_qa_evidence(self):
        self.cli('goal', '--title', 'First task', '--accept', 'First behavior')
        qa = self.root / '.harness/QA_PLAN.md'
        self.assertIn('## A1: First behavior', qa.read_text())
        qa.write_text(qa.read_text() + '\nOld evidence marker\n')
        self.cli('goal', '--title', 'Second task', '--accept', 'Second behavior', '--replace')
        self.assertNotIn('Old evidence marker', qa.read_text())
        self.assertIn('## A1: Second behavior', qa.read_text())
        archived = list((self.root / '.harness/runs').glob('archived-*/QA_PLAN.md'))
        self.assertEqual(len(archived), 1)
        self.assertIn('Old evidence marker', archived[0].read_text())

    def test_task_guidance_is_generated_but_not_preloaded(self):
        self.configure()
        for name in ['TASK_WORKFLOW.md', 'QUALITY.md', 'FEEDBACK.md']:
            self.assertTrue((self.root / 'docs/harness' / name).exists())
        context = self.cli('context').stdout
        self.assertIn('docs/harness/TASK_WORKFLOW.md', context)
        self.assertIn('.harness/QA_PLAN.md', context)
        self.assertNotIn('Example: for a CSV-export task', context)

    def test_dry_run_creates_nothing(self):
        self.root = Path(self.tmp.name) / 'absent'
        self.cli('init', '--dry-run')
        self.assertFalse(self.root.exists())

    def test_symlink_rejected_before_mutation(self):
        other = Path(self.tmp.name) / 'outside'
        other.mkdir()
        self.root = Path(self.tmp.name) / 'symlink-project'
        self.root.mkdir()
        (self.root / 'docs').symlink_to(other, target_is_directory=True)
        self.cli('init', expected=2)
        self.assertEqual(list(other.iterdir()), [])
        self.assertFalse((self.root / '.harness').exists())

    def test_check_requires_worker_and_coverage(self):
        self.cli('goal', '--title', 'Goal', '--accept', 'Criterion')
        self.cli('check', expected=2)
        c = json.loads((self.root / '.harness/config.json').read_text())
        c['worker_argv'] = [sys.executable, '-c', 'pass']
        self.config(c)
        self.cli('check', expected=2)

    def test_goal_replace_archives(self):
        self.cli('goal', '--title', 'Old', '--accept', 'Old acceptance')
        self.cli('goal', '--title', 'New', '--accept', 'New acceptance', expected=2)
        self.cli('goal', '--title', 'New', '--accept', 'New acceptance', '--replace')
        archives = list((self.root / '.harness/runs').glob('archived-*/goal.json'))
        self.assertEqual(len(archives), 1)
        self.assertEqual(json.loads(archives[0].read_text())['title'], 'Old')
        self.assertEqual(self.state()['status'], 'ready')

    def test_packet_refuses_overflow(self):
        self.configure(context_max_bytes=10)
        self.cli('context', expected=2)
        self.assertEqual(self.state()['status'], 'ready')

    def test_command_does_not_use_shell(self):
        self.configure(worker="from pathlib import Path; Path('$(touch unsafe)').write_text('literal')")
        self.cli('run')
        self.assertFalse((self.root / 'unsafe').exists())
        self.assertTrue((self.root / '$(touch unsafe)').exists())

    def test_success_requires_checks(self):
        self.configure(worker="print('completed')", check='raise SystemExit(1)', max_iterations=1)
        self.cli('run', expected=2)
        self.assertEqual(self.state()['status'], 'budget_exhausted')

    def test_repair_loop(self):
        self.configure(worker="from pathlib import Path; p=Path('count'); p.write_text(str(int(p.read_text())+1) if p.exists() else '1')",
                       check="from pathlib import Path; raise SystemExit(0 if Path('count').read_text()=='2' else 1)")
        self.cli('run')
        state = self.state()
        self.assertEqual(state['status'], 'completed')
        self.assertEqual(state['iteration'], 2)
        self.assertEqual(len(state['results']), 4)
        packet = (self.root / state['run'] / 'iteration-2.md').read_text()
        self.assertIn('Previous verification', packet)
        self.assertIn('exit=1', packet)

    def test_failure_circuit_breaker(self):
        self.configure(check='raise SystemExit(1)', max_consecutive_failures=2)
        self.cli('run', expected=2)
        self.assertEqual(self.state()['status'], 'blocked')
        self.assertEqual(self.state()['iteration'], 2)

    def test_worker_failure_not_retried(self):
        self.configure(worker='raise SystemExit(1)')
        self.cli('run', expected=2)
        self.assertEqual(self.state()['status'], 'blocked')
        self.assertEqual(len(self.state()['results']), 1)

    def test_timeout_stops(self):
        self.configure(worker='import time; time.sleep(10)', command_timeout_seconds=1)
        self.cli('run', expected=2)
        self.assertEqual(self.state()['results'][0]['reason'], 'timeout')
        self.assertFalse((self.root / '.harness/run.lock').exists())

    def test_total_time_budget(self):
        self.configure(worker='import time; time.sleep(10)', run_timeout_seconds=1)
        self.cli('run', expected=2)
        self.assertEqual(self.state()['status'], 'budget_exhausted')

    def test_cancellation_records_state_and_releases_lock(self):
        self.configure(worker="from pathlib import Path; import time; Path('started').touch(); time.sleep(10)")
        proc = subprocess.Popen([sys.executable, str(SCRIPT), '--root', str(self.root), 'run'],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            deadline = time.monotonic() + 5
            while not (self.root / 'started').exists() and time.monotonic() < deadline:
                time.sleep(0.02)
            self.assertTrue((self.root / 'started').exists())
            proc.send_signal(signal.SIGINT)
            self.assertEqual(proc.wait(timeout=5), 2)
            self.assertEqual(self.state()['status'], 'cancelled')
            self.assertFalse((self.root / '.harness/run.lock').exists())
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()

    def test_log_size_stops(self):
        self.configure(worker="print('x'*10000)", log_max_bytes=100)
        self.cli('run', expected=2)
        self.assertEqual(self.state()['results'][0]['reason'], 'log_limit')

    def test_config_tampering_stops(self):
        self.configure(worker="from pathlib import Path; p=Path('.harness/config.json'); p.write_text(p.read_text()+' ')")
        self.cli('run', expected=2)
        self.assertEqual(self.state()['status'], 'blocked')
        self.assertIn('changed during execution', self.state()['detail'])

    def test_interrupted_run_requires_reconciliation(self):
        self.configure()
        p = self.root / '.harness/state.json'
        s = self.state(); s['status'] = 'running'; p.write_text(json.dumps(s))
        self.cli('run', expected=2)
        self.cli('run', '--resume-reconciled')
        self.assertEqual(self.state()['status'], 'completed')

    def test_lock_prevents_overlapping_run(self):
        self.configure()
        (self.root / '.harness/run.lock').write_text('existing owner')
        self.cli('run', expected=2)
        self.assertEqual((self.root / '.harness/run.lock').read_text(), 'existing owner')

    def test_invalid_criterion_id(self):
        c = self.configure()
        c['checks'][0]['criteria'] = ['NONEXISTENT']
        self.config(c)
        self.cli('check', expected=2)

    def test_zero_budget_rejected(self):
        self.configure(max_iterations=0)
        self.cli('check', expected=2)

    def test_worker_receives_goal_on_stdin(self):
        self.configure(worker="import sys; from pathlib import Path; Path('received').write_text(sys.stdin.read())",
                       check="from pathlib import Path; assert 'Expected behavior exists' in Path('received').read_text()")
        self.cli('run')
        self.assertIn('Authoritative goal', (self.root / 'received').read_text())

    def test_installed_script_works_without_starter(self):
        self.configure()
        result = subprocess.run([sys.executable, 'scripts/harness.py', 'check'], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
