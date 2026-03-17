# Kit Model and Rules

This document is the compact control-model specification for the workflow kit.
It intentionally merges the earlier workflow-overview, interaction, evidence-backed gate model, and reusable control semantics into one place.

## 1. Core layers

### Design source
The project's own outline/spec/proposal.
This is the high-level intent source, not the runtime control plane.

### Execution source
A project-private control plane under:
- `AGENTS.md`
- `docs/mainline/*`
- `.agents/skills/*`

### Reports and shared state
Primary durable state files:
- `docs/mainline/STATUS.md`
- `docs/mainline/reports/phase_gate_latest.txt`
- `docs/mainline/reports/acceptance_latest.txt`
- `docs/mainline/reports/evidence_latest.txt`
- `docs/mainline/reports/worked_example_verification_latest.md`
- `docs/mainline/reports/worked_example_verification_latest.json`
- optional terminal summary files
- optional watcher-state files when long-running jobs are used

## 2. Reusable versus project-private material

### Reusable material
Reusable content includes:
- the control-plane structure,
- skill roles,
- supervisor loop logic,
- terminal mode semantics,
- report conventions,
- environment profile semantics shared by similar projects,
- optional wait-state and watcher semantics.

### Project-private material
Project-private content includes:
- project name and objective,
- gate definitions,
- acceptance metrics,
- codebase map,
- authoritative files/tests,
- exact prompts after adaptation,
- project-specific environment deltas,
- current progress state,
- any scientific-gate to engineering-gate dependency mapping.

### Rule
The generic kit must not retain project-private details from the source project.

## 3. Interaction and control model

### Early-stage interaction
In early gates, a human may review each iteration.
The assistant and Codex operate through bounded gate loops.

### Low-touch interaction
As the project stabilizes, the workflow should shift from:
- prompt-by-prompt human steering

to:
- supervisor-driven bounded loops,
- report-file review,
- gate-boundary intervention only.

### Required durable artifacts
Every significant bounded iteration should leave durable artifacts in the repository:
- phase-gate report
- acceptance report
- evidence report
- worked-example report (human-readable and machine-readable)
- updated status
- if long-running jobs are used, durable wait-state / watcher artifacts

### Why this matters
The workflow should not depend on the ephemeral memory of a single Codex chat session.
A fresh assistant or new Codex session must be able to recover state from files.

## 4. Gate model

This kit supports two gate modes.

### Single-track gate mode
A single bounded gate sequence is authoritative.
A gate is truly passed only when:
1. the gate's acceptance contract is satisfied, and
2. the gate's required evidence pack is complete and reviewable.

### Science-first dual-gate mode
When the project outline defines both scientific and engineering gates, the project-private layer should run in science-first dual-gate mode.

In this mode:
- the **active scientific gate** is authoritative for allowed work,
- supporting engineering gates exist only to make the scientific judgment durable and reviewable,
- engineering PASS alone may never advance the mainline,
- overall progression requires **scientific PASS + required engineering PASS + required evidence complete**.

#### Scientific gates
Scientific gates judge whether the main claim, sub-claim, or research hypothesis of the current stage is established.

#### Supporting engineering gates
Engineering gates judge whether the implementation, export, replay, environment, artifact, or evaluation support needed for the active scientific gate is complete and reviewable.

#### Overall progression judgment
In dual-gate mode, the stage-level progression judgment should be written separately from the raw scientific or engineering sub-judgments.

Recommended semantics:
- `PASS`: scientific PASS and required engineering PASS and required evidence complete.
- `FAIL`: scientific FAIL, or evidence directly contradicts the gate claim.
- `INCONCLUSIVE`: scientific evidence or engineering evidence is incomplete.
- `BLOCKED`: canonical validation or required infrastructure cannot currently be exercised.

## 4A. Code truth and stale-control-plane correction
If current code, configs, or durable artifacts conflict with older private-layer wording, executable truth wins.
The workflow should allow:
- gate wording to be corrected,
- stale PASS judgments to be downgraded or reopened when the formal standard changes,
- path names or learner names to be rewritten so that the control plane matches reality.

## 4B. Smoke evaluation versus formal gate evaluation
Many projects need both:
- smoke / worked-example checks for cheap falsification or debugging, and
- formal gate evaluation for the real stage judgment.
Smoke results may support debugging, worked examples, or early rejection, but should not by themselves count as formal PASS unless the acceptance contract explicitly says so.

## 4C. Trade-off judgment rule
If benchmark-style metrics improve while an important diagnostic metric materially worsens, the default gate judgment should be `INCONCLUSIVE` unless the formal acceptance contract already states that the specific regression is acceptable.

## 5. Evidence-backed judgment model

A contract-only PASS is often too weak for low-touch automation.
The repository owner should be able to understand why a gate passed by inspecting durable evidence, not by trusting a chat summary.

### Minimum evidence pack
Each active gate should define, at minimum:
- quantitative indicators that directly support the gate objective,
- at least one human-reviewable artifact or visualization when applicable,
- one minimal worked example with input, intermediate steps, and output,
- exact command provenance and artifact paths,
- a concise explanation of why the evidence is sufficient.

### Durable outputs
The default durable evidence outputs are:
- `docs/mainline/reports/evidence_latest.txt`
- `docs/mainline/reports/worked_example_verification_latest.md`
- `docs/mainline/reports/worked_example_verification_latest.json`
- timestamped archive copies under `docs/mainline/reports/archive/`

## 6. Bounded supervisor loop

The normal bounded loop is:
1. identify gate mode,
2. identify the active gate or active scientific gate,
3. identify required supporting engineering gates when applicable,
4. identify blocking acceptance and evidence conditions,
5. execute the smallest valid step,
6. evaluate acceptance,
7. evaluate evidence completeness,
8. update status and reports,
9. stop.

The workflow should not rely on indefinite waiting inside one loop.
Long-running work must become documented wait-state.

## 7. Durable wait-state and dual-plane monitoring

### Wait-state rule
If a training or evaluation job outlives one bounded iteration, the workflow should convert that work into durable wait-state.
The current loop should:
- start or confirm the job,
- record job identity and artifact paths,
- record completion conditions,
- record the next resume action,
- record the re-entry condition for bounded review,
- mark the current state as `INCONCLUSIVE` or `BLOCKED` as appropriate,
- stop.

### Remote watcher
This kit may optionally deploy a repository-local watcher script that:
- polls the remote job,
- checks completion conditions,
- runs post-completion commands,
- generates or refreshes small report-ready files,
- writes durable watcher state.

### Local latest-doc listener
When later review depends on synchronized local latest docs, the workflow should also support a local latest-doc listener that:
- polls remote status markers and small summary/report files,
- updates the local latest docs/reports needed for bounded review,
- does not pull checkpoints or other large artifacts by default,
- exits when the remote job completes or fails and local latest docs are current.

The remote watcher and local latest-doc listener are control-plane helpers, not replacements for the bounded supervisor.
The final scientific progression judgment still belongs to the documented acceptance flow.
Long-running remote jobs should not be launched when local review depends on synchronized latest docs and no local listener path is ready.

## 8. Terminal mode

Terminal mode is the state in which the documented mainline has reached its accepted terminal gate.

When terminal mode is active:
- stop by default,
- do not propose a new gate,
- do not generate a new algorithm-development step,
- write/update a terminal summary report,
- allow only bounded terminal revalidation.

Leaving terminal mode requires an explicit update to the authoritative docs.

## Derived state views (low-token) and anti-drift rule
Projects may maintain *derived views* for low-token per-iteration loops:
- `docs/mainline/CURRENT_LOOP_BRIEF.md`
- `docs/mainline/loop_state_latest.json`
- `docs/mainline/CURRENT_GATE_PACK.md`

These are not authoritative. They must be validated against canonical sources before use, and regenerated after any state-bearing change.
If a derived view conflicts with canonical docs or executable truth, treat it as stale and fall back to the canonical control plane.


## Prompt provenance layer
Projects may optionally archive the exact execution prompt used each iteration.
This improves recoverability for mid-project cold starts and auditability.
Prompt archives are not authoritative over canonical docs or executable truth.


## Gate registry (outline decoupling)
The outline expresses long-horizon goals and stage intent. Running gate semantics are hot-updatable and live in a registry-backed gate layer under `docs/mainline/gates/`.
If present, the registry is the primary source of current gate semantics. Changes to registry/gate docs must invalidate derived views and trigger regeneration.

