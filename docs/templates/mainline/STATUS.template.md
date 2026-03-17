# {{PROJECT_NAME}} Mainline Status

This file tracks the current authoritative state for document-driven automation.
It is the shared memory for new Codex sessions and supervisor-driven loops.

## Current state
- Current code snapshot status: {{CURRENT_CODE_STATUS}}
- Gate mode: `{{GATE_MODE}}`
- Active gate: `{{INITIAL_ACTIVE_GATE}}`
- Active scientific gate: `{{INITIAL_ACTIVE_SCIENTIFIC_GATE}}`
- Supporting engineering gate(s): {{INITIAL_SUPPORTING_ENGINEERING_GATES}}
- Gate registry mode: `enabled`  (set to `disabled` only if the project explicitly opts out)
- Gate registry: `docs/mainline/gates/REGISTRY.json`
- Gate registry version: `not-yet-declared`
- Active gate definition file (from registry): `not-yet-declared`
- Active gate version (from registry): `not-yet-declared`
- Terminal mainline mode: `{{TERMINAL_MODE_INITIAL}}`
- Mainline authority: `docs/mainline/*`
- Default-off modules: {{DEFAULT_OFF_MODULES_INLINE}}
- Scientific status: `{{INITIAL_SCIENTIFIC_STATUS}}`
- Engineering support status: `{{INITIAL_ENGINEERING_STATUS}}`
- Overall progression eligibility: `{{INITIAL_OVERALL_STATUS}}`
- Evidence bundle reviewed: `no`
- Current evidence tier: `not-yet-declared`
- Local latest-doc listener status: `not-required-or-not-yet-declared`
- Local latest sync status: `not-yet-declared`
- Cold-start recovery mode: `inactive`
- Prompt provenance status: `not-yet-declared`

## Why the current gate is active
{{WHY_CURRENT_GATE_ACTIVE}}

## Why the current scientific gate is active
{{WHY_CURRENT_SCIENTIFIC_GATE_ACTIVE}}

## Current blockers
### Scientific blockers
{{SCIENTIFIC_BLOCKERS}}

### Engineering-support blockers
{{ENGINEERING_BLOCKERS}}

## Canonical environment evidence tracker
{{CANONICAL_ENV_TRACKER}}

## Running / pending jobs
{{RUNNING_PENDING_JOBS}}

## Next allowed action type
{{NEXT_ALLOWED_ACTION_TYPE}}

## Next smallest valid step
{{NEXT_SMALLEST_STEP}}

## Latest evidence
{{LATEST_EVIDENCE}}

## Re-entry condition
not-yet-declared

## Latest evidence artifact pointers
- Phase/gate report: `docs/mainline/reports/phase_gate_latest.txt`
- Acceptance report: `docs/mainline/reports/acceptance_latest.txt`
- Evidence report: `docs/mainline/reports/evidence_latest.txt`
- Worked example (md): `docs/mainline/reports/worked_example_verification_latest.md`
- Worked example (json): `docs/mainline/reports/worked_example_verification_latest.json`
- Watcher report (if used): `docs/mainline/reports/training_watch_latest.txt`

## Derived state views (low-token iteration aids)
These are *derived views* and must be validated before use.
- Brief: `docs/mainline/CURRENT_LOOP_BRIEF.md`
- State JSON: `docs/mainline/loop_state_latest.json`
- Current gate pack: `docs/mainline/CURRENT_GATE_PACK.md`


## Prompt provenance artifacts (optional)
- Prompt used (latest): `docs/mainline/reports/prompt_used_latest.md`
- Prompt provenance (json): `docs/mainline/reports/prompt_provenance_latest.json`

## Recovery artifacts (optional)
- Recovery summary: `docs/mainline/recovery/RECOVERY_SUMMARY.md`
- Recovery state (json): `docs/mainline/recovery/RECOVERY_STATE.json`

## Gate registry artifacts (hot-updatable gates)
- Gate registry: `docs/mainline/gates/REGISTRY.json`
- Active gate (optional): `docs/mainline/gates/active_gate.json`
- Gate change log: `docs/mainline/gates/history/gate_change_log.md`
- Scientific gate docs: `docs/mainline/gates/scientific/*`
- Engineering gate docs: `docs/mainline/gates/engineering/*`
