---
name: mainline-supervisor
description: Supervises one bounded mainline loop for a project using this kit. Determines the active gate or active scientific gate, proposes or executes the smallest next valid step, triggers acceptance evaluation, and writes results back to reports and status files.
---

# Mainline Supervisor

Use this skill when a repository is operating in document-driven automation mode and you need to advance the mainline by one controlled step.

## Required reading order
### Tier A — low-token default
1. `AGENTS.md`
2. `docs/mainline/CURRENT_LOOP_BRIEF.md`
3. `docs/mainline/loop_state_latest.json`
4. `docs/mainline/CURRENT_GATE_PACK.md`
5. latest reports under `docs/mainline/reports/*latest*`

Before relying on Tier A, run `python tools/validate_state_views.py`.
If validation is `STALE` or `CONFLICTED`, fall back to Tier B.

### Tier B — canonical fallback
1. `AGENTS.md`
2. `START_AUTOMATION.md`
3. `docs/mainline/INDEX.md`
4. `docs/mainline/PLAN.md`
5. `docs/mainline/IMPLEMENT.md`
6. `docs/mainline/STATUS.md`
7. `docs/mainline/METRICS_ACCEPTANCE.md`
8. `docs/mainline/EVIDENCE_REQUIREMENTS.md`
9. `docs/mainline/FAILURE_PLAYBOOK.md`
10. `docs/mainline/ENVIRONMENT_AND_VALIDATION.md`
11. `docs/mainline/CODEBASE_MAP.md`
12. `docs/mainline/SUPERVISOR_STATE_MACHINE.md`
13. `docs/runbooks/mainline_phase_gate_runbook.md`
14. if gate registry exists, `docs/mainline/gates/REGISTRY.json` and the active gate definition file

## Purpose
This skill is a **bounded supervisor**, not an unrestricted autonomous researcher.
Its job is to:
- determine gate mode,
- determine the active gate or active scientific gate,
- identify required supporting engineering gates when applicable,
- identify the blocking acceptance condition,
- produce or execute the smallest next valid step,
- avoid scope expansion,
- route failures into the documented fallback path,
- write back the updated state,
- leave durable evidence artifacts that justify the current gate judgment.

## Hard rules
- Never widen scope beyond the current gate.
- Never enable default-off modules unless the documents explicitly promote them.
- Never introduce new algorithmic mechanisms during gate plumbing unless a targeted validation failure proves a minimal scoped fix is required.
- The active scientific gate is authoritative when dual-gate mode is active.
- Never continue engineering progression that is not directly serving the current scientific gate.
- Prefer canonical remote validation when local execution is blocked or non-canonical.
- If `CURRENT_GATE_PACK.md` is degraded or the active gate registry is invalid, fall back to canonical docs before deciding the next step.
- During G0, prioritize environment inheritance verification over any algorithm coding.
- If the next required step is long-running, convert it into durable wait-state rather than waiting indefinitely.
- If later review depends on synchronized local latest docs, verify or establish the local latest-doc listener path before launching the long-running job.
- When terminal mode is active, stop by default and allow only bounded terminal revalidation.

## Output requirements
For each invocation, produce:
1. `gate mode`
2. `active gate or active scientific gate`
3. `required supporting engineering gate(s)`
4. `blocking scientific acceptance condition`
5. `blocking engineering-support condition`
6. `smallest next valid step`
7. `task type`
8. `out-of-scope modules`
9. `fallback path if blocked or failed`
10. update `docs/mainline/STATUS.md` if state materially changed
11. write the full result to the appropriate report files under `docs/mainline/reports/`
12. ensure any required evidence/worked-example outputs are present before treating a gate as passed
