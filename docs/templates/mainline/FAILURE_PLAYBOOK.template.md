# {{PROJECT_NAME}} Failure Playbook

Use this file when a gate does not pass.

{{FAILURE_PLAYBOOK_BODY}}

## Evidence-gap rule
If acceptance looks satisfied but the required evidence pack is incomplete, do not open a new branch. Keep the gate `INCONCLUSIVE` and close the evidence gap first.

## Wait-state / watcher failure modes
If the project uses durable wait-state or watcher support, also classify and handle:
- job never started,
- log path missing,
- log stops updating beyond the allowed timeout,
- checkpoint or metrics artifact missing after apparent completion,
- remote HEAD mismatch,
- watcher process stopped unexpectedly,
- post-completion pull or report-generation command failed.

These are control-plane or environment failures unless the produced evidence itself contradicts the scientific claim.

## Control-plane correction failures
- If current code/config/artifact truth conflicts with stale control-plane wording, correct the control plane first rather than preserving stale language.
- If a gate was previously treated as passed only by smoke-tier evidence and the formal standard later changes, downgrade or reopen the old judgment instead of stretching the old evidence.

## Long-job synchronization failures
- If a remote job completes but local latest docs remain stale, treat this as a monitoring/synchronization failure, not as scientific completion.
- If later bounded review depends on local latest docs and no listener path is ready, do not launch the next long-running remote job.

## Trade-off results
- If benchmark metrics improve while diagnostics materially worsen, do not auto-PASS. Keep the gate `INCONCLUSIVE` until the acceptance contract explicitly resolves the trade-off.

## Gate registry failure modes
If gate registry is enabled (`docs/mainline/gates/REGISTRY.json` exists), treat these as hard blockers:
- Active gate points to a missing definition file
- Active gate id in STATUS conflicts with registry active_scientific_gate
- Gate dependency cycle or depends_on references missing gates
- Gate was superseded/disabled but still active
- Gate formal standard upgraded but STATUS/acceptance/evidence reports did not reflect the upgrade

Default response: mark progression `INCONCLUSIVE`, repair registry/docs, regenerate derived views.
