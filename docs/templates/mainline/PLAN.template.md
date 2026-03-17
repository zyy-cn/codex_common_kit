# {{PROJECT_NAME}} Mainline Plan

## 1. Purpose
This file is the source of truth for the current project automation mainline.

Main claim to prove:

> {{MAINLINE_OBJECTIVE}}

The automation system must prioritize proving this claim over expanding the system.

## 2. Gate mode
This project runs in gate mode:
- `{{GATE_MODE}}`

If this is `science-first-dual-gate`, scientific gates are authoritative and engineering gates are subordinate support. Engineering progression must directly serve the current scientific gate and may not expand into unrelated work.

## 3. Mainline phases and gates
{{GATE_DEFINITIONS}}

Each gate or gate pair must define:
- its **global judgment rules** in `METRICS_ACCEPTANCE.md`,
- its **global evidence rules** in `EVIDENCE_REQUIREMENTS.md`, and
- its **gate-specific formal contract / smoke contract / fallback / evidence details** in the gate registry-backed gate document under `docs/mainline/gates/`.

When a project uses both smoke / worked-example checks and formal gate evaluation, the formal gate contract remains authoritative for PASS / FAIL / INCONCLUSIVE. When a gate registry is enabled, current running gate semantics must be read from the active gate document rather than inferred from outline prose or only from the global metrics/evidence files.

## 4. Default-off research branches
{{DEFAULT_OFF_BRANCH_DETAILS}}

## 5. Exploration policy
Exploration is allowed only when:
- the current gate explicitly requires it, and
- `STATUS.md` records the uncertainty, the smallest proposed experiment, and the fallback path.

If a result is inconclusive, prefer narrowing the current design rather than opening another branch.

## 6. Wait-state policy
If the current gate depends on a long-running training or evaluation job:
- the current bounded loop should convert that work into durable wait-state,
- `STATUS.md` should record the job identity, artifact targets, completion condition, and next resume action,
- remote watcher support may collect remote state or summary outputs, but final progression still depends on the documented acceptance flow.
- if later review depends on synchronized local latest docs, a local latest-doc listener should also be available before the long-running job is launched.
- every wait-state should define an explicit local re-entry condition.
