---
name: mainline-phase-gate-check
description: Determine the active mainline gate or active scientific gate, supporting engineering gates, blocking conditions, smallest next valid step, and fallback path using the project-private document-driven control layer.
---

# Mainline Phase/Gate Check

Use this skill when you need to decide what the repository should do next under the active mainline.

## Read order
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
2. `docs/mainline/INDEX.md`
3. `docs/mainline/PLAN.md`
4. `docs/mainline/STATUS.md`
5. `docs/mainline/METRICS_ACCEPTANCE.md`
6. `docs/mainline/EVIDENCE_REQUIREMENTS.md`
7. `docs/mainline/FAILURE_PLAYBOOK.md`
8. `docs/mainline/CODEBASE_MAP.md`
9. `docs/mainline/ENVIRONMENT_AND_VALIDATION.md`
10. if gate registry exists, `docs/mainline/gates/REGISTRY.json` and the active gate definition file

## Your task
Output a concise structured decision with:
1. gate mode
2. active gate or active scientific gate
3. required supporting engineering gate(s)
4. why that gate is active
5. blocking scientific acceptance conditions
6. blocking engineering-support conditions
7. explicitly out-of-scope modules
8. smallest next valid task
9. evidence tier needed next: `smoke/worked-example` or `formal`
10. task type: `engineering-support`, `scientific-evaluation`, `wait-state-setup`, or `fallback-only`
11. fallback path if that task does not pass
12. exact files likely to be touched
13. exact commands likely to be run
14. the minimum required scientific evidence pack
15. the minimum required engineering evidence pack
16. whether a local latest-doc listener must be ready before any long-running remote job launched by this step
17. whether overall progression can change this iteration

## Hard rules
- Do not widen scope.
- Do not enable default-off modules.
- Never select a task that does not directly serve the active scientific gate when dual-gate mode is active.
- If evidence is missing, mark the gate `INCONCLUSIVE` rather than guessing.
- Prefer smaller implementation steps over larger redesigns.
- If the next required step is a long-running job, convert it into durable wait-state instead of waiting indefinitely.
- If later review depends on synchronized local latest docs, explicitly say whether the local latest-doc listener must be ready first.
- Write the result to `docs/mainline/reports/phase_gate_latest.txt` and a timestamped archive copy.
- If the gate decision depends on a specific evidence pack, reference the required evidence outputs explicitly.
