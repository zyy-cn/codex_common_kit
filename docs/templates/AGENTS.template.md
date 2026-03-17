# {{PROJECT_NAME}} Automation AGENTS

This repository runs in **document-driven automation mode**.

## Read protocol (anti-drift, low-token capable)

### Tier A — low-token default (most iterations)
1. Validate derived views: `python tools/validate_state_views.py`.
2. If OK, read only:
   - `docs/mainline/OPERATING_CONSTITUTION.md` (authoritative compact rules)
   - `docs/mainline/CURRENT_LOOP_BRIEF.md` (derived view)
   - `docs/mainline/loop_state_latest.json` (derived view)
   - `docs/mainline/CURRENT_GATE_PACK.md` (derived view)
   - latest reports under `docs/mainline/reports/*latest*`

### Tier B — canonical fallback (required on conflict / new session / gate change)
If validation returns STALE/CONFLICTED, or if you are starting a fresh session, changing gate/standard, entering terminal mode, or anything is ambiguous, fall back to the canonical control plane and read in this order:
1. `docs/mainline/INDEX.md`
2. `docs/mainline/PLAN.md`
3. `docs/mainline/IMPLEMENT.md`
4. `docs/mainline/STATUS.md`
5. `docs/mainline/gates/REGISTRY.json` (if present; primary source of running gate semantics)
6. active gate document referenced by the registry (if present)
7. `docs/mainline/METRICS_ACCEPTANCE.md`
8. `docs/mainline/EVIDENCE_REQUIREMENTS.md`
9. `docs/mainline/FAILURE_PLAYBOOK.md`
10. `docs/mainline/ENVIRONMENT_AND_VALIDATION.md`
11. `docs/mainline/CODEBASE_MAP.md`
{{OPTIONAL_CONTRACT_REFS}}

**Anti-drift rule:** derived views never override canonical docs or executable truth. If they disagree, treat derived views as stale and regenerate via `python tools/render_state_views.py`.

## Mission
The current mainline exists to prove the project's core claim:

> {{MAINLINE_OBJECTIVE}}

Any code change that does not directly strengthen that claim should **not** enter the mainline by default.

## Authority and precedence
Priority order:
1. This `AGENTS.md`
2. `docs/mainline/*`
3. repo-specific skills under `.agents/skills/*`
4. code and tests
5. user prompt for the current session, as long as it does not conflict with 1-4

Historical task packs, old workflow docs, handoff notes, milestone memos, and historical prompts are **not authoritative** in this workflow.

## Default-on mainline scope
{{DEFAULT_ON_SCOPE}}

## Default-off modules
Do **not** enable these unless the current phase/gate explicitly allows them:
{{DEFAULT_OFF_SCOPE}}

## Gate hierarchy and precedence
- Gate mode: `{{GATE_MODE}}`
- In `single-track` mode, the active gate is authoritative.
- In `science-first-dual-gate` mode, the **active scientific gate** is authoritative for what work is allowed next.
- Supporting engineering gates exist only to make the active scientific gate reviewable and reproducible.
- No engineering PASS may activate the next scientific gate by itself.
- If scientific judgment is `FAIL` or `INCONCLUSIVE`, do not advance unrelated engineering work.

## Operating style
- Make the **smallest valid step** toward the current active gate or active scientific gate.
- Do not widen scope to make a failing result look better.
- Prefer the documented fallback path over adding a new mechanism.
- If docs and code disagree, correct the control plane toward current code/config/artifact truth instead of preserving stale wording.
- If the blocker is missing implementation, missing training start, or a missing execution path, prioritize implementing or starting that path instead of staying in document-only reconciliation.
- Smoke / worked-example results may support debugging and worked examples, but they do not by themselves justify formal PASS unless the acceptance contract explicitly says so.
- If long-running work is required, convert it into documented wait-state instead of unbounded waiting.
- If later review depends on synchronized local latest docs, ensure the local latest-doc listener path is ready before launching the long-running job.

## Validation model
- Local checks are informative.
- Canonical PASS is determined by the remote validation model in `docs/mainline/ENVIRONMENT_AND_VALIDATION.md`.
- A remote PASS only counts if remote `HEAD == intended local commit`.
- A gate PASS only counts if the acceptance contract and the required evidence pack are both complete.
- In dual-gate mode, overall progression counts only if scientific PASS and required engineering PASS are both satisfied.
- Environment mismatch, wrapper failure, push-route failure, or missing canonical bootstrap evidence must be classified as `BLOCKED` or `INCONCLUSIVE`, not as algorithmic failure.

## Reporting discipline
- Every phase/gate check must write `docs/mainline/reports/phase_gate_latest.txt` plus a timestamped archive copy.
- Every acceptance evaluation must write `docs/mainline/reports/acceptance_latest.txt` plus a timestamped archive copy.
- Every evidence review must write `docs/mainline/reports/evidence_latest.txt` plus a timestamped archive copy.
- Every gate requiring a worked example must also write `docs/mainline/reports/worked_example_verification_latest.md` and `.json` plus timestamped archive copies.
- Every material wait-state change should update `docs/mainline/reports/training_watch_latest.txt` or an equivalent watcher-state report when watcher support is used.
- When a local latest-doc listener is part of the project-private layer, local latest-doc sync status should also be reflected in `STATUS.md` and/or watcher-state reports.
- `docs/mainline/STATUS.md` must be updated whenever the active gate, blockers, acceptance status, evidence status, wait-state, or canonical evidence materially change.
