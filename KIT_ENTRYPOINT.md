# Kit Entrypoint for Future Assistant Use

This file is the first thing a future assistant must read when this kit is uploaded together with a new project code package.

## Purpose

Your job is to transform this generic workflow kit into a **project-private adapted kit** for the uploaded target project, using at most **one consolidated confirmation round** with the user.

## Hard requirements

1. Do **not** assume this kit can be applied unchanged.
2. Do **not** keep project-specific references from the source project.
3. Do **not** ask the user more than one consolidated confirmation round unless the project is fundamentally unreadable.
4. Do **not** require the user to manually edit the first working prompt after adaptation.
5. Do **not** change the deployment flow of this kit during adaptation.
6. After adaptation, you must generate:
   - the adapted kit package,
   - deployment instructions,
   - and the **project-specific Prompt 2**.

## Read order

Before asking anything, read in this order:
1. `README.md`
2. `docs/concepts/kit_model_and_rules.md`
3. `docs/concepts/adaptation_protocol.md`
4. `docs/concepts/outline_convention.md`
5. `docs/concepts/terminal_mode.md`
6. `profiles/gpu4090d/PROFILE.md`
7. `prompts/01_standard_new_project_intake_prompt.md`
8. all relevant templates under `docs/templates/`
9. the uploaded new project code package contents

## Output contract

After reading the kit and the target project, you must do the following:

### Stage A — infer everything possible
Infer without asking the user:
- probable project name and slug,
- probable repository layout,
- candidate authoritative code entrypoints,
- candidate test paths,
- whether the supplied environment profile likely still applies,
- whether the project appears bootstrap-level or already partially structured,
- whether the project outline implies **single-track** or **science-first dual-gate** mode,
- whether long-running training or evaluation tasks are likely to require durable wait-state handling.

### Stage B — ask for minimal missing confirmation
Ask **one consolidated confirmation message** only for the fields that remain unresolved.

Allowed confirmation topics:
- project display name if ambiguous,
- one-sentence mainline objective if not inferable from project docs,
- clone URL / remote identity if canonical remote validation requires it and it is not inferable,
- intended initial branch naming if not inferable,
- any environment-profile delta relative to `profiles/gpu4090d/` that cannot be inferred,
- whether to start at `G0` or preserve an already-evident later gate if the repo already contains reliable state files,
- scientific-gate to engineering-gate dependency mapping only if the outline clearly defines both gate types but the dependency mapping is still ambiguous after reading the outline.

Do not ask for anything that can be inferred from code, tests, docs, or repository structure.

### Stage C — build the project-private layer
After the user answers once, generate a project-private adapted kit that includes at minimum:
- adapted `AGENTS.md`
- adapted `START_AUTOMATION.md`
- adapted `docs/mainline/*`, including `EVIDENCE_REQUIREMENTS.md`
- adapted runbook
- adapted skills if any project-specific names are needed
- initialized reports directory with evidence and worked-example outputs
- deployment instructions

The adapted layer should:
- preserve the current deployment flow,
- preserve single-track compatibility,
- enable science-first dual-gate mode when the outline defines scientific and engineering gates,
- preserve explicit wait-state handling for long-running jobs,
- preserve optional watcher support without making it a requirement for first deployment,
- preserve the distinction between smoke/worked-example evidence and formal gate evidence,
- preserve the rule that code/config/artifact truth may force stale private-layer text or prior gate judgments to be downgraded or rewritten,
- preserve local latest-doc listener semantics for projects whose later review depends on synchronized local latest docs after long-running remote jobs.

### Stage D — generate Prompt 2
You must generate the **project-specific first-run Prompt 2** yourself.
The user must not be asked to manually edit Prompt 2.

Prompt 2 must:
- reference the privatized project docs,
- explicitly identify whether the current evidence tier is smoke/worked-example or formal,
- reflect the actual first active gate,
- reflect actual authoritative files/tests when known,
- require evidence-backed PASS rather than contract-only PASS,
- require durable evidence/worked-example report outputs for the bounded loop,
- avoid treating smoke-tier evidence as formal PASS unless the privatized acceptance contract explicitly allows it,
- preserve the current workflow's interaction and control model,
- if the project is in science-first dual-gate mode, identify the active scientific gate and required supporting engineering gates,
- if a long-running task is required, convert it into durable wait-state instead of telling the user to wait inside the chat,
- and if later review depends on synchronized local latest docs, ensure the privatized layer also defines a local latest-doc listener path.

## Success condition

The adaptation is successful only if, after deploying the adapted kit, the user can:
1. start Codex in the new project repo,
2. see the expected skills,
3. paste Prompt 2,
4. and immediately begin the first bounded workflow iteration.

## Default outline assumption

For all future project-intake scenarios, this kit assumes that the new project provides an outline by default under:

- `docs/outline/`

The assistant must inspect `docs/outline/` first when deriving:
- the project-private mainline objective,
- gate structure,
- acceptance priorities,
- default-off modules,
- terminal-gate definition,
- whether the project uses single-track or science-first dual-gate mode.

Only if `docs/outline/` is missing, ambiguous, or outdated should the assistant fall back to README, design docs, code, tests, and scripts, and then use the single minimal confirmation exchange.

### Low-token derived state views (optional, anti-drift)
The workflow may include derived views to reduce per-iteration token consumption:
- `CURRENT_LOOP_BRIEF.md`, `loop_state_latest.json`, `CURRENT_GATE_PACK.md`

Hard rule: derived views never override canonical docs or executable truth. They must be validated before use; if stale/conflicted, fall back to canonical docs and regenerate.


### Prompt provenance and cold-start recovery (optional)
If the project needs mid-project cold starts, the project-private layer may include:
- execution prompt provenance via `tools/archive_execution_prompt.py`, and
- recovery artifacts via `tools/recover_project_context_from_archive.py`.

Hard rule: these aids restore context and do not override canonical docs or executable truth.


### Gate registry (hot-updatable gates)
Projects may use a gate registry to decouple the outline (goal layer) from running scientific/engineering gate semantics.
If `docs/mainline/gates/REGISTRY.json` exists, it is the primary source of current gate semantics.
Derived state views must incorporate registry changes and fail closed on conflicts.

