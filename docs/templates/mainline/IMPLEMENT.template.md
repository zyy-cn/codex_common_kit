# {{PROJECT_NAME}} Mainline Implement Runbook

This file defines how Codex should work inside the repository.

## 1\. Before editing code
Always do these first:

### Tier A — low-token default (most iterations)
1. Run `python tools/validate_state_views.py`.
2. If OK, read only:
   - `docs/mainline/OPERATING_CONSTITUTION.md`
   - `docs/mainline/CURRENT_LOOP_BRIEF.md`
   - `docs/mainline/loop_state_latest.json`
   - `docs/mainline/CURRENT_GATE_PACK.md`
   - latest reports under `docs/mainline/reports/*latest*`
3. Confirm the smallest next valid step from `CURRENT_LOOP_BRIEF.md`.

### Tier B — canonical fallback (required on conflict / new session / gate change)
If validation is STALE/CONFLICTED or anything is ambiguous:
1. Read `AGENTS.md`.
2. Determine gate mode and active gate from `STATUS.md`.
3. If gate registry exists, treat it as the primary source of running gate semantics:
   - read `docs/mainline/gates/REGISTRY.json`
   - read the active gate document referenced by the registry
3. Identify blocking acceptance conditions from `METRICS_ACCEPTANCE.md`.
4. Identify required evidence pack from `EVIDENCE_REQUIREMENTS.md`.
5. Identify the smallest valid step and fallback.
6. After any state-changing iteration, regenerate derived views: `python tools/render_state_views.py`.

Do not code before the active gate, evidence tier (smoke vs formal), blocker, and next smallest valid step are clear.

## 1A. Gate-registry-first rule (hot-updatable scientific gates)
If `docs/mainline/gates/REGISTRY.json` exists, it is the primary execution-constraint source for **current** scientific/engineering gates.
The outline is a goal layer and must not be used to infer or freeze running gate semantics.

When a gate is hot-updated (add/modify/supersede/disable):
1) update gate doc(s) under `docs/mainline/gates/` and update `REGISTRY.json`;
2) append `docs/mainline/gates/history/gate_change_log.md`;
3) update `STATUS.md` if active gate / blocker / formal standard changed;
4) regenerate derived views: `python tools/render_state_views.py`.

## 2\. Scope control
- Edit only files needed for the current gate.
- Do not enable default-off modules.
- Do not broaden a failing experiment into a larger redesign.
- Do not reinterpret environment failures as algorithmic failures.
- In dual-gate mode, do not continue engineering progression that does not directly serve the active scientific gate.
- If the blocker is missing implementation, missing training start, or a missing execution path, do not remain in document-only reconciliation; prioritize the smallest real implementation or launch step that serves the active scientific gate.
- Do not treat smoke-tier evidence as formal PASS unless the acceptance contract explicitly allows it.

## 3. Command discipline
- Local checks are informative.
- Canonical PASS depends on `ENVIRONMENT_AND_VALIDATION.md`.
- A gate PASS depends on both the acceptance contract and the required evidence pack.
- In dual-gate mode, overall stage progression depends on scientific PASS and required engineering PASS together.
- Record files changed, commands run, local results, remote results, intended commit, remote HEAD, and whether they match.

## 4. Output discipline
- Task artifacts belong under `codex/<task_dir>/`.
- Mainline gate and acceptance artifacts belong under `docs/mainline/reports/`.
- Do not write loose `*_output.txt` files in the repo root.

## 5. Mandatory report outputs
- every phase/gate check must write `docs/mainline/reports/phase_gate_latest.txt`
- every acceptance evaluation must write `docs/mainline/reports/acceptance_latest.txt`
- every evidence review must write `docs/mainline/reports/evidence_latest.txt`
- every gate requiring a worked example must write `docs/mainline/reports/worked_example_verification_latest.md` and `.json`
- long-running jobs should update `docs/mainline/reports/training_watch_latest.txt` when watcher support is used
- all of the above should also write timestamped archival copies under `docs/mainline/reports/archive/`
- report outputs must be sufficient for a future session to understand why the gate was or was not passed
- all state-bearing outputs must update `docs/mainline/STATUS.md` if state materially changed

## 6. Long-running training and durable wait-state
If a training or evaluation job will outlive the current bounded iteration:
1. start or confirm the job,
2. write the job identity, artifact paths, completion condition, and next resume action into `STATUS.md`,
3. mark the state `INCONCLUSIVE` or `BLOCKED` as appropriate,
4. stop the current loop instead of waiting indefinitely inside chat.

Optional watcher policy:
- If `tools/watch_training_job.py` is available and the project has a watcher manifest, it may be launched under a project-approved durable runner such as `nohup`, `tmux`, `systemd`, `cron`, or an equivalent remote service.
- The remote watcher may poll remote state, run post-completion commands, and write watcher-state reports.
- If later review depends on synchronized local latest docs, a local latest-doc listener path should be prepared before the long-running job is launched.
- The local latest-doc listener should sync only the small latest docs / summaries needed for review by default, not checkpoints or other large artifacts.
- The watcher and listener must not independently declare the scientific gate passed.

## 7. Terminal accepted gate rule
When the accepted terminal gate is active and already `PASS`:
- stop automatically
- do not propose or execute a new coding step
- write/update `docs/mainline/reports/mainline_terminal_summary.txt`
- treat bounded terminal revalidation as the only allowed follow-up mode under the current mainline
