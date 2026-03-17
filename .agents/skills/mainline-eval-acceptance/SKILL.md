---
name: mainline-eval-acceptance
description: Evaluate the latest implementation or experiment result against the project-private acceptance contract and decide scientific, engineering-support, and overall PASS, FAIL, INCONCLUSIVE, or BLOCKED judgments.
---

# Mainline Evaluate Acceptance

Use this skill after a coding or experiment step.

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
Return a concise structured judgment with:
1. gate mode
2. active gate or active scientific gate being evaluated
3. required supporting engineering gate(s)
4. evidence reviewed
5. scientific acceptance judgment
6. engineering-support judgment
7. overall progression judgment
8. scientific status: PASS / FAIL / INCONCLUSIVE / BLOCKED
9. engineering status: PASS / FAIL / INCONCLUSIVE / BLOCKED
10. overall status: PASS / FAIL / INCONCLUSIVE / BLOCKED
11. which scientific conditions passed
12. which scientific conditions failed or are missing
13. which engineering conditions passed
14. which engineering conditions failed or are missing
15. which evidence requirements passed or are missing
16. whether the next gate may activate
17. if not, the exact fallback path
18. what should be written back to `STATUS.md`

## Hard rules
- Do not claim PASS when canonical validation is missing but required.
- Do not claim PASS on stale-commit remote validation.
- Do not mark overall PASS from engineering PASS alone.
- If key metrics are required by the gate but missing, return `INCONCLUSIVE`.
- If the available evidence is smoke/worked-example tier only and the formal gate contract requires a full protocol evaluation, return `INCONCLUSIVE` rather than stretching smoke evidence into formal PASS.
- If acceptance is satisfied but required evidence is missing, return `INCONCLUSIVE`, not `PASS`.
- If a long-running job is still in progress and the required evidence is not yet complete, keep the result `INCONCLUSIVE` or `BLOCKED` as appropriate.
- Write the result to `docs/mainline/reports/acceptance_latest.txt`, `docs/mainline/reports/evidence_latest.txt`, and timestamped archive copies.
