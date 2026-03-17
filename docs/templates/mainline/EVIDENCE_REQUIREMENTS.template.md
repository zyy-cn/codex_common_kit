# {{PROJECT_NAME}} Evidence Requirements

This file defines the minimum durable evidence required before a gate may be marked `PASS`.

## 1. Universal evidence pack requirements
Every active gate should provide, at minimum:
- quantitative indicators that directly support the gate objective,
- the exact commands run and the artifact paths produced,
- one minimal worked example with inputs, intermediate steps, and outputs,
- a concise explanation of why the evidence is sufficient,
- archive copies under `docs/mainline/reports/archive/` for durable recovery.

## 2. Standard durable outputs
Unless a gate explicitly says otherwise, produce:
- `docs/mainline/reports/evidence_latest.txt`
- `docs/mainline/reports/worked_example_verification_latest.md`
- `docs/mainline/reports/worked_example_verification_latest.json`
- timestamped archive copies for each of the above

## 3. Scientific evidence requirements
{{SCIENTIFIC_EVIDENCE_RULES}}

## 4. Engineering-support evidence requirements
{{ENGINEERING_EVIDENCE_RULES}}

## 5. Gate-specific evidence requirements
{{GATE_EVIDENCE_RULES}}

## 6. Long-running job evidence requirements
When a gate depends on a long-running job, the durable evidence pack should also include:
- the job identity or watcher manifest used,
- intended commit and remote HEAD when canonical remote execution matters,
- log paths, artifact paths, and completion conditions,
- watcher-state output if watcher support is used,
- post-completion pull or report-generation outputs when applicable.

## 7. Judgment rule
- If acceptance is satisfied but the required evidence pack is incomplete, return `INCONCLUSIVE`, not `PASS`.
- If the evidence contradicts the gate claim, return `FAIL`.
- If canonical validation is required and unavailable, return `BLOCKED` or `INCONCLUSIVE` according to `ENVIRONMENT_AND_VALIDATION.md`.

## Smoke versus formal evidence
Smoke / worked-example evidence may support debugging, quick falsification, or cheap sanity checks, but it does not by itself satisfy a formal gate unless the gate contract explicitly says so. Formal gate evidence should follow the full accepted protocol for that gate.

## Local latest-doc synchronization evidence
When long-running remote jobs require synchronized local latest docs for later bounded review, the evidence pack should also record:
- whether a local latest-doc listener was required,
- which remote small files it polled or synchronized,
- which local latest docs/reports were updated, and
- the explicit local re-entry condition used for the next bounded review.

## Machine-extractable gate evidence blocks (optional but recommended)
To enable low-token `CURRENT_GATE_PACK.md` generation, you may wrap per-gate evidence requirements in markers:

- `<!-- GATE_EVIDENCE_START:<GATE_ID> -->`
- `<!-- GATE_EVIDENCE_END:<GATE_ID> -->`

Example:
<!-- GATE_EVIDENCE_START:S1 -->
Gate S1 evidence requirement text...
<!-- GATE_EVIDENCE_END:S1 -->

If markers are not present, the gate pack generator will fall back to degraded mode and point back to canonical docs.

## Prompt provenance evidence
When prompt provenance is enabled, the evidence pack should record:
- the path to `docs/mainline/reports/prompt_used_latest.md`, and
- the matching archive pointer under `docs/mainline/reports/archive/` for that iteration.

## Cold-start recovery evidence
When a mid-project cold start occurs, the evidence pack should record:
- the recovery artifacts under `docs/mainline/recovery/`, and
- any conflicts found between recovered context and current executable truth.


## Gate-specific evidence belongs in gate documents
When gate registry is enabled, per-gate evidence contracts should be defined in:
- `docs/mainline/gates/<type>/<GATE_ID>.md`

This file remains the **global** evidence semantics layer (formal vs smoke evidence, recovery evidence, prompt provenance evidence, listener evidence).

