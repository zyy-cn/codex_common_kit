# {{PROJECT_NAME}} Supervisor State Machine

## Purpose
This file defines the bounded state machine for the mainline supervisor.

## States
- `gate-progression`
- `wait-state`
- `blocked`
- `inconclusive`
- `terminal-mainline`

## Transition rules
{{STATE_MACHINE_RULES}}

Smoke / worked-example results may inform the next action, but they do not by themselves count as formal PASS unless the acceptance contract explicitly allows it.
A transition to the next gate is allowed only after an evidence-backed formal `PASS`, not after a contract-only candidate pass.
In dual-gate mode, a transition to the next scientific gate is allowed only after scientific PASS, required engineering PASS, and required evidence completeness.
If later bounded review depends on synchronized local latest docs, long-running remote jobs should only enter durable wait-state after the local latest-doc listener path is ready.
If the formal standard for a gate changes, previously accepted smoke-tier or provisional judgments may be downgraded or reopened.
