# Codex Mainline Workflow Kit

A reusable, document-driven automation kit for research and engineering projects that need:

- a durable **control plane** for Codex/GPT-assisted development,
- explicit **mainline gates** with bounded progression,
- clear separation between **scientific gates** and **supporting engineering gates** when the project outline defines both,
- explicit **acceptance**, **evidence**, **fallback**, and **wait-state** rules,
- canonical **remote validation** under a shared environment profile,
- a **supervisor** that can move from gate progression to terminal-mode revalidation,
- low-touch human oversight instead of prompt-by-prompt manual steering.

This repository is a **workflow kit**, not a copy of any specific project.
It intentionally separates:

- **public workflow machinery** that is reusable,
- **environment profiles** that are reusable within the same infrastructure,
- **project-private layer** that must be generated for each new project.

## What this kit is for

Use this kit when all of the following are true:

- You want to develop a project through **document-driven automation** instead of ad hoc prompting.
- You want Codex/GPT to operate through a clearly defined **mainline** with gates, acceptance, fallback, wait-state handling, and terminal mode.
- You want a shared **canonical validation** contract, including remote runner semantics.
- You are working in the **same or equivalent environment profile** as the one shipped in `profiles/gpu4090d/`.
- You want a future assistant to be able to adapt this kit to a new project after reading the kit and the new project package, with at most **one minimal confirmation round** from you.

## What this kit is not for

Do not use this kit as-is when:

- your project has no stable environment or validation semantics,
- your project cannot expose authoritative files/tests for each phase,
- your project needs unconstrained exploratory coding with no bounded gate model,
- your environment is fundamentally different from the supplied profile and you do not intend to create a new profile.

## Core design principles

This kit preserves the deployment and interaction model proven in the source workflow:

1. **Design source and execution source are different.**
   - Design source: the project's own outline/spec/proposal.
   - Execution source: `AGENTS.md` + `docs/mainline/*`.

2. **The workflow is gate-driven.**
   - Work progresses through bounded gates.
   - Each gate has acceptance, failure handling, evidence, and out-of-scope rules.

3. **Science-first dual-gate mode is supported without changing deployment flow.**
   - If the outline defines both scientific and engineering gates, the adapted project should run in **science-first dual-gate mode**.
   - Scientific gates decide whether the main claim is established.
   - Engineering gates only provide the minimum durable support needed to judge the active scientific gate.
   - Overall stage progression requires **scientific PASS + required engineering PASS + required evidence complete**.

4. **Canonical remote validation matters.**
   - Local checks are informative.
   - Canonical PASS depends on the configured remote validation contract.
   - `remote HEAD == intended local commit` is required for canonical PASS.

5. **Code truth outranks stale control-plane prose.**
   - If current code, configs, or durable artifacts conflict with older private-layer wording, the control plane must be corrected to match current executable truth.
   - Older gate conclusions and path names may be downgraded, reopened, or rewritten when the formal standard or real implementation changes.

6. **Long-running work must become durable wait-state, not chat-memory waiting.**
   - Training or evaluation jobs that outlive one bounded loop must be documented as wait-state.
   - Remote watcher support may monitor remote execution, but projects that rely on local latest docs for later review must also support a local latest-doc listener.
   - Long-running jobs should not be launched when later review depends on synchronized local latest docs and the local listener path is not ready.
   - Final scientific progression still depends on the bounded supervisor and documented acceptance rules.

7. **Smoke evidence and formal gate evidence are different tiers.**
   - Small slices, one-video checks, or worked examples may support debugging and early falsification.
   - They do not, by themselves, justify formal gate PASS unless the acceptance contract explicitly says so.

8. **The human does not write every next-step prompt.**
   - Skills and supervisor documents define the control logic.
   - The assistant derives the next bounded step from project state.

9. **Terminal mode exists.**
   - Once the documented mainline reaches an accepted terminal gate, the workflow stops by default.
   - Only bounded terminal revalidation remains allowed unless a new scope is explicitly opened.

## Repository structure

```text
codex-mainline-workflow-kit/
  README.md
  KIT_ENTRYPOINT.md
  .codex/
    config.toml
  .agents/
    skills/
      mainline-phase-gate-check/
      mainline-eval-acceptance/
      mainline-supervisor/
  docs/
    concepts/
      kit_model_and_rules.md
      adaptation_protocol.md
      outline_convention.md
      terminal_mode.md
    templates/
      AGENTS.template.md
      START_AUTOMATION.template.md
      mainline/
        INDEX.template.md
        PLAN.template.md
        IMPLEMENT.template.md
        STATUS.template.md
        METRICS_ACCEPTANCE.template.md
        EVIDENCE_REQUIREMENTS.template.md
        FAILURE_PLAYBOOK.template.md
        CODEBASE_MAP.template.md
        SUPERVISOR_STATE_MACHINE.template.md
        reports/
          README.template.md
      runbooks/
        mainline_phase_gate_runbook.template.md
  profiles/
    gpu4090d/
      PROFILE.md
      ENVIRONMENT_AND_VALIDATION.template.md
      profile.example.json
      bootstrap_links.example.json
  prompts/
    01_standard_new_project_intake_prompt.md
    02_project_specific_first_run_prompt_spec.md
  tools/
    bootstrap_new_project.py
    render_project_templates.py
    run_mainline_loop.py
    watch_training_job.py
    local_watch_remote_latest.py
    remote_verify_project.sh
    check_canonical_runner_bootstrap_links.py
  examples/
    minimal_project/
      project_answers.example.json
      training_watch_manifest.example.json
      local_latest_listener_manifest.example.json
      README.md
```

## Gate modes

This kit supports two gate modes.

### Single-track gate mode
Use this when the project outline defines one bounded gate sequence and does not separate scientific and engineering gates.

### Science-first dual-gate mode
Use this when the project outline defines both:
- **scientific gates**, and
- **supporting engineering gates**.

In this mode:
- the **active scientific gate** is authoritative for allowed work,
- engineering work is subordinate to the active scientific gate,
- engineering PASS alone may never advance the mainline,
- the next scientific gate may activate only after the current scientific gate has an evidence-backed PASS and all required engineering support is also PASS.

## Two-prompt interaction model

This kit is built around **two prompts**.

### Prompt 1 — fixed, future standard intake prompt
You use this when you upload:

- this kit package, and
- a new project code package.

Prompt 1 is **fixed**. Its job is to start the adaptation flow.

The future assistant must then:

1. read `KIT_ENTRYPOINT.md` and the relevant kit docs,
2. inspect the new project package,
3. ask you for **one consolidated minimal confirmation** if needed,
4. after your reply, generate:
   - a **project-private adapted kit package**,
   - deployment instructions,
   - and **Prompt 2** for that specific project.

### Prompt 2 — generated by the assistant, not by you
Prompt 2 is **not** something you manually edit.

After the future assistant adapts the kit to the new project, **the assistant must generate Prompt 2 for you**.

Prompt 2 is the **first working prompt** for the privatized project. It should:

- read the privatized `AGENTS.md` and `docs/mainline/*`,
- determine the first active gate,
- run the first bounded workflow step,
- write/update reports,
- and tell you how to continue.

## Assistant-assisted deployment flow (recommended)

This is the default way to use the kit.

### Step 1
Upload:

- the kit archive, and
- the new project archive.

### Step 2
Send the fixed Prompt 1 from:

- `prompts/01_standard_new_project_intake_prompt.md`

### Step 3
Answer the assistant's **one minimal confirmation request**.

The assistant should only ask for information it cannot infer from:

- the kit docs,
- the environment profile,
- the project code and tests,
- the project repository structure.

### Step 4
Receive from the assistant:

- a project-private adapted kit package,
- deployment instructions,
- Prompt 2 for the newly privatized project.

### Step 5
Deploy the adapted kit into the new project repository root.

### Step 6
Use Prompt 2 to start the project's first real workflow iteration.

## Self-serve bootstrap flow (optional)

If you do not want assistant-assisted intake, you may bootstrap a project yourself.

### Step 1
Prepare a project answers file using:

- `examples/minimal_project/project_answers.example.json`

### Step 2
Run:

```bash
python tools/bootstrap_new_project.py \
  --target-repo /path/to/new/project \
  --project-answers /path/to/project_answers.json \
  --profile gpu4090d
```

### Step 3
Review the generated project-private layer.

### Step 4
Start Codex in the target repo and use a project-specific first-run prompt. If you want the assistant to generate Prompt 2 automatically, use the assistant-assisted flow instead.

## Low-token iteration support (anti-drift)
This kit may generate derived state views for cheaper per-iteration Codex interactions:
- `docs/mainline/CURRENT_LOOP_BRIEF.md`
- `docs/mainline/loop_state_latest.json`
- `docs/mainline/CURRENT_GATE_PACK.md`

These files are **derived views**, not a replacement for canonical docs. Validate with `python tools/validate_state_views.py`. If stale/conflicted, fall back to canonical docs and regenerate with `python tools/render_state_views.py`.


## Prompt provenance (optional)
This kit can archive the execution prompt used for each iteration to support mid-project cold starts:
- archive tool: `python tools/archive_execution_prompt.py --prompt-file <path>`
- outputs: `docs/mainline/reports/prompt_used_latest.md` and `docs/mainline/reports/archive/prompt_used_<timestamp>.md`

Prompt archives restore execution intent and do not override canonical docs or executable truth.


## Cold-start recovery (optional)
For mid-project cold starts, you may generate recovery artifacts from latest + archive reports:
- `python tools/recover_project_context_from_archive.py`
- outputs: `docs/mainline/recovery/RECOVERY_SUMMARY.md` and `docs/mainline/recovery/RECOVERY_STATE.json`

Recovery restores context only; it does not override current executable truth.


## Gate registry (hot-updatable scientific gates)
This kit supports separating long-horizon outline goals from hot-updatable running gate semantics.
When enabled, gate semantics live under `docs/mainline/gates/`:
- `REGISTRY.json` (primary source of current gate semantics)
- per-gate documents under `gates/scientific/` and `gates/engineering/`
- `history/gate_change_log.md`

Hot update requires no redeploy: update gate doc(s) + `REGISTRY.json` + change log, then refresh state views (`python tools/render_state_views.py`).

