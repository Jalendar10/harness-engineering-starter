# Reusable Harness Engineering Starter

Add goal-driven AI engineering to an existing or new project with one command.
The starter generates Markdown guidance, goal/handoff files, configuration, and a
Python loop runner. It uses only the Python 3.10+ standard library.

## Quick start from GitHub

```bash
git clone https://github.com/Jalendar10/harness-engineering-starter.git
cd harness-engineering-starter
python3 scripts/harness.py --root /path/to/your/project init
```

Replace `/path/to/your/project` with your project directory. The command generates
the Markdown files and runner while preserving existing files. You can also use
GitHub's **Use this template** button for a new repository.

Then, from your target project:

```bash
python3 scripts/harness.py goal \
  --title "Describe the task to complete" \
  --accept "Describe an observable success condition"
```

Use the interactive assistant prompt below, or configure `worker_argv` and real
acceptance checks in `.harness/config.json`, then run `check` followed by `run`.
No API key or paid service is required to generate the files or run this starter's
tests. Actual AI execution requires your chosen agent and its normal access.

## Set up any project

Run from this starter directory, using the path of your project:

```bash
python3 scripts/harness.py --root /path/to/project init --dry-run
python3 scripts/harness.py --root /path/to/project init
```

Setup creates missing files, preserves existing files, and appends an idempotent
reference to existing `AGENTS.md` and `CLAUDE.md`. It does not install packages, run
project code, change Git history, or impose an application framework. Review the
printed `keep` entries: existing files are deliberately not upgraded or merged.
Keep this starter checkout or ZIP to initialize additional projects; the installed
runner is self-contained for goal, context, check, status, and run commands.

## Generated structure

```text
project/
├── AGENTS.md                   # Small harness reference; existing rules preserved
├── CLAUDE.md                   # Same portable reference for another host
├── HARNESS_ENGINEER.md         # Detailed operating guide; load on demand
├── scripts/harness.py          # Setup, goals, context, validation, bounded loop
├── .harness/
│   ├── START.md                # Minimal startup instructions
│   ├── config.json             # Trusted worker/check argv and finite limits
│   ├── GOAL.md                 # Human-readable goal
│   ├── goal.json               # Created by the goal command; authoritative criteria
│   ├── HANDOFF.md              # Compact progress and next action
│   ├── QA_PLAN.md              # Fresh criterion-to-proof worksheet for each goal
│   ├── state.json              # Created by goal/run; current status
│   ├── .gitignore              # Excludes logs, locks, and volatile state
│   └── runs/                   # Created on execution; snapshots and evidence
└── docs/harness/
    ├── INDEX.md                # Navigation instead of loading every document
    ├── PROJECT.md              # Populate from existing project evidence
    ├── TASK_WORKFLOW.md        # Setup through real task completion
    ├── QUALITY.md              # Project quality requirements and owners
    ├── FEEDBACK.md             # Recurring failures become reusable improvements
    ├── LOOP.md
    ├── CONTEXT.md
    ├── SECURITY.md
    ├── GOVERNANCE.md
    ├── VERIFICATION.md
    ├── DECISIONS.md
    └── SOURCES.md
```

Your existing source directories, tests, infrastructure, and CI remain the project
structure. Link them from PROJECT.md. The `templates/` directory in this starter is
the canonical source for generated documentation; edit it for future installations.

## Use in an interactive coding assistant

Inside the target project:

```bash
python3 scripts/harness.py goal \
  --title "Fix the checkout total calculation" \
  --accept "A cart with two items and a discount produces the expected total" \
  --accept "Existing checkout behavior still passes its regression tests"
python3 scripts/harness.py context
```

The goal command also creates `.harness/QA_PLAN.md` with a proof section for each
acceptance criterion. Fill in real scenarios and check commands before automatic
execution. Replacing a goal archives the previous QA evidence and starts it fresh.
The worksheet supports review; its text is not treated as a passing check.

Then give the assistant this instruction:

> Read .harness/START.md, the current goal, and docs/harness/TASK_WORKFLOW.md.
> Inspect this project and fill PROJECT.md from evidence. Select applicable quality
> requirements and fill .harness/QA_PLAN.md with real verification methods. Carry the
> task through implementation, integration, repair, and QA within the existing scope
> and budgets. Keep HANDOFF.md current. Continue authorized steps without repeated
> prompts to proceed. Stop for genuine blockers, and show evidence for each criterion
> before claiming completion.

This mode works without configuring a command-line worker. Merely creating files
does not start an agent or guarantee automatic discovery by every host.

## Run an automatic loop

Configure `.harness/config.json` in the target project. The worker must be an
installed, trusted CLI or adapter that accepts a prompt on stdin, runs in the
project directory, and exits when one bounded work unit is done. Configure its
model, credentials, sandbox, approvals, and provider limits in that adapter.
The starter does not guess vendor-specific CLI flags or bypass permission prompts.

Example configuration shape (replace paths and checks with real project commands):

```json
{
  "version": 1,
  "worker_argv": ["python3", "/absolute/path/to/your_agent_adapter.py"],
  "checks": [
    {
      "name": "checkout acceptance and regression",
      "argv": ["python3", "-m", "unittest", "tests.test_checkout"],
      "criteria": ["A1", "A2"]
    }
  ],
  "limits": {
    "max_iterations": 5,
    "max_consecutive_failures": 3,
    "command_timeout_seconds": 600,
    "run_timeout_seconds": 1800,
    "context_max_bytes": 24000,
    "log_max_bytes": 2000000
  }
}
```

Check commands run with the same prompt on stdin and must exit nonzero on failure.
They must actually test the claimed criterion IDs. Use check scripts for complex
commands; argv is executed without an implicit shell. The worker must not change
the goal, runner, config, or acceptance tests to manufacture success.

```bash
python3 scripts/harness.py check
python3 scripts/harness.py run
python3 scripts/harness.py status
```

```text
Read goal + compact handoff
          ↓
Check budgets and frozen contract
          ↓
Run one worker iteration → run all acceptance checks
          ↑                         ↓
          └── feedback + repair ─── fail (within limits)
                                    ↓ pass
                              Record completion
```

`check` is validation only; `run` executes the configured commands. A worker saying
"done" cannot terminate the loop successfully by itself. Nonzero worker exit,
interrupted checks, changed contracts, and exhausted budgets stop the run with an
explicit state. Exit code 0 means all configured checks passed; exit code 2 means
incomplete work or invalid configuration. Test adequacy still needs engineering review.

The runner uses sequential processes, not automatic multi-agent delegation. Each
iteration starts a worker process; a fresh model session depends on the adapter.
Independent QA can be configured as a trusted check adapter when authorized.

## Context, cost, and security boundaries

- Startup includes small entrypoints, the goal, the project map, and the handoff.
  Detailed guides, source files, and logs are fetched only when relevant.
- Oversized startup packets fail visibly; important rules are not silently truncated.
- Iterations, timeouts, consecutive failures, and injected prompt bytes are bounded.
  Log size is polled, so a fast-writing process can temporarily exceed the limit.
- Actual model tokens, tool-context growth, and billing require provider/runtime
  controls. The displayed token estimate is approximate; no cost savings are claimed.
- Commands inherit the launcher's environment and privileges. This is not an OS
  sandbox, policy engine, secrets filter, or compliance certification. Use the agent
  host's real controls and protect verification/policy files outside the worker's
  write permissions when strong isolation is required.
- Logs may contain sensitive data. Review before sharing; set retention and access
  controls in the project. There is no background scheduler or automatic publication.

Automatic `run` currently requires POSIX (macOS/Linux) for process-group cleanup.
Bootstrap and context tooling use portable Python. Workers should not daemonize or
escape their process group; stronger process isolation belongs in the host/container.
Do not expect a development server started by the worker to survive that invocation:
launch and tear it down inside a verification script, or use a separately managed service.

## Recover and change goals

After cancellation or a failed command, inspect `.harness/state.json`, logs, and
actual side effects. Update the handoff before rerunning. A crash leaving `running`
requires `run --resume-reconciled` after inspection. A stale `run.lock` must only be
removed after confirming its owning process has stopped. Completed runs are not
reused as proof for later source changes; a new run checks again.

To deliberately replace a goal and archive its previous state:

```bash
python3 scripts/harness.py goal --replace \
  --title "New outcome" --accept "New observable criterion"
```

Then update the configured checks to match the new criteria. Budgets apply per run;
starting another run is an explicit new budget decision.

## Verify this starter

```bash
python3 -m unittest discover -s tests -v
```

Tests use temporary projects and deterministic Python workers, not paid AI calls.
They exercise file preservation, dry runs, symlink rejection, acceptance coverage,
repair cycles, circuit breaking, timeouts, contract changes, locks, and resumption.

## References

The small knowledge map and architecture-check guidance draw on
[OpenAI's harness engineering article](https://openai.com/index/harness-engineering/).
The feedback loop and structured handoff draw on
[Anthropic's long-running application harness article](https://www.anthropic.com/research/harness-design-long-running-apps).
The original guide also synthesizes the two user-provided PDFs; see
[HARNESS_ENGINEER.md](HARNESS_ENGINEER.md) and [source notes](templates/docs/harness/SOURCES.md).
The starter's configuration defaults and implementation are adaptations, not vendor guarantees.

## Applying the supplied talk

The timestamped `aie-harness-engineering.json` transcript informed the new task
workflow, quality requirements, QA worksheet, and feedback procedure. See
[the task workflow](docs/harness/TASK_WORKFLOW.md) and
[source notes](docs/harness/SOURCES.md) for the mapping. The transcript is not
bundled into startup context or redistributed. This starter applies its practical
ideas without adopting blanket claims about capability, cost, or unrestricted autonomy.

For already initialized projects, `init` deliberately preserves existing files.
Review and merge updated guidance from `templates/` and the updated runner rather
than expecting `init` to overwrite local customizations.

## License and contributions

Original code and documentation are MIT licensed. The two attributed FEEDBACK
worksheets use CC BY 4.0; see [third-party notices](THIRD_PARTY_NOTICES.md).
Preserve the applicable notices when redistributing. To propose changes, open a
pull request with a concrete use case and run the test command above. Do not
include credentials, private task logs, or proprietary source attachments.
