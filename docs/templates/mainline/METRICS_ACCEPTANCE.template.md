# {{PROJECT_NAME}} Metrics and Acceptance

This file defines gate-level acceptance for the mainline.

## 1. Evaluation tiers
### Smoke / worked-example tier
Smoke-tier checks may support debugging, worked examples, cheap falsification, or low-cost sanity checks. They do not by themselves justify formal gate PASS unless the gate contract explicitly says so.

### Formal gate tier
Formal gate evaluation is authoritative for PASS / FAIL / INCONCLUSIVE and should follow the project's full accepted protocol.

## 2. Mainline metric priority
Primary metrics:
{{PRIMARY_METRICS}}

Secondary / supporting metrics:
{{SECONDARY_METRICS}}

Formal gate metric layers should distinguish between:
- benchmark / protocol-standard metrics, and
- project diagnostics needed to interpret failure modes or regressions.

## 3. Gate acceptance policy
{{GATE_ACCEPTANCE_RULES}}

## 4. Scientific acceptance
{{SCIENTIFIC_ACCEPTANCE_RULES}}

## 5. Engineering support acceptance
{{ENGINEERING_ACCEPTANCE_RULES}}

## 6. Overall progression rule
{{OVERALL_PROGRESSION_RULES}}

## 7. Relationship to evidence requirements
A gate may pass only if:
1. its acceptance contract is satisfied, and
2. its required evidence pack from `EVIDENCE_REQUIREMENTS.md` is complete and reviewable.

In dual-gate mode, overall progression may pass only if:
1. scientific acceptance is satisfied,
2. required engineering support acceptance is satisfied, and
3. required evidence is complete and reviewable.

## 8. PASS / FAIL / INCONCLUSIVE semantics
- `PASS`: required acceptance is satisfied, evidence is complete, and the next gate may become active.
- `FAIL`: the gate is not satisfied or evidence directly contradicts the gate claim; the fallback path must be used.
- `INCONCLUSIVE`: evidence is insufficient or incomplete; do not widen scope, first close the evidence gap.
- `BLOCKED`: environment or validation preconditions prevent canonical evaluation.

## 9. Trade-off judgment rule
If benchmark or headline metrics materially improve while an important diagnostic metric materially worsens, the default formal judgment should be `INCONCLUSIVE` unless the gate contract already states that the specific regression is acceptable.

## 10. Standard-upgrade downgrade rule
If a project later upgrades the formal standard for a gate, earlier smoke-tier or provisional PASS judgments may be downgraded, reopened, or relabeled so that the control plane matches the new formal standard.

## 11. Machine-extractable gate contract blocks (optional but recommended)
To enable low-token `CURRENT_GATE_PACK.md` generation, you may wrap per-gate formal contracts in markers:

- `<!-- GATE_CONTRACT_START:<GATE_ID> -->`
- `<!-- GATE_CONTRACT_END:<GATE_ID> -->`

Example:
<!-- GATE_CONTRACT_START:S1 -->
Gate S1 formal acceptance contract text...
<!-- GATE_CONTRACT_END:S1 -->

If markers are not present, the gate pack generator will fall back to degraded mode and point back to canonical docs.


## Gate-specific metrics live in gate documents
When gate registry is enabled, per-gate metric lists and per-gate formal acceptance contracts should be defined in:
- `docs/mainline/gates/<type>/<GATE_ID>.md`

This file remains the **global** judgment rule layer (smoke vs formal, trade-off defaults, standard upgrade semantics).

