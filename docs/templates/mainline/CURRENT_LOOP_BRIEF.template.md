# Current Loop Brief (Derived View)

**Derived view / anti-drift notice:**
This file is a compact *derived view* for low-token iterations.
It must be validated against canonical docs before use.
If validation fails, fall back to canonical docs and regenerate.

- generated_at: `not-yet-generated`
- source_digest: `not-yet-generated`
- state_version: `not-yet-generated`

## Read protocol (default)
1) Validate state views: `python tools/validate_state_views.py`
2) If OK, read only:
   - `docs/mainline/CURRENT_LOOP_BRIEF.md`
   - `docs/mainline/loop_state_latest.json`
   - `docs/mainline/CURRENT_GATE_PACK.md`
   - latest reports under `docs/mainline/reports/*latest*`
3) If STALE/CONFLICTED, read canonical control plane (`STATUS.md`, gate contracts, evidence requirements, etc.) and regenerate via `python tools/render_state_views.py`.

## Current gate & tier
- active_gate: `not-yet-generated`
- active_scientific_gate: `not-yet-generated`
- evidence_tier: `not-yet-generated`  (smoke/worked-example or formal)

## Current blocker summary
not-yet-generated

## Next smallest valid step
not-yet-generated

## Formal standard reminder
not-yet-generated

## Re-entry condition
not-yet-generated

## Required outputs this iteration
- `docs/mainline/reports/phase_gate_latest.txt`
- `docs/mainline/reports/acceptance_latest.txt`
- `docs/mainline/reports/evidence_latest.txt`
- `docs/mainline/reports/worked_example_verification_latest.md` (if required)
- `docs/mainline/reports/worked_example_verification_latest.json` (if required)
- `docs/mainline/reports/training_watch_latest.txt` (if wait-state/watcher used)
- `docs/mainline/CURRENT_LOOP_BRIEF.md` (regenerate)
- `docs/mainline/loop_state_latest.json` (regenerate)
- `docs/mainline/CURRENT_GATE_PACK.md` (regenerate on gate change)

## Pointers
- constitution: `docs/mainline/OPERATING_CONSTITUTION.md`
- canonical status: `docs/mainline/STATUS.md`
- gate registry (if enabled): `docs/mainline/gates/REGISTRY.json`
- current gate pack: `docs/mainline/CURRENT_GATE_PACK.md`
- recovery summary (if any): `docs/mainline/recovery/RECOVERY_SUMMARY.md`
- prompt archive (if any): `docs/mainline/reports/prompt_used_latest.md`
