# Adaptation Protocol

This document explains how a future assistant should privatize this generic kit for a new project.
It merges the earlier adaptation protocol and reusable-versus-private guidance into one file.

## Goal
Take:
- this kit, and
- a new project package

And produce:
- a project-private adapted kit,
- deployment instructions,
- the project-specific first-run Prompt 2.

## Adaptation phases
1. read the kit entry docs,
2. inspect the target project,
3. infer as much as possible,
4. ask one consolidated minimal confirmation,
5. render the project-private layer,
6. generate Prompt 2,
7. provide deployment steps.

## Minimal confirmation philosophy
The assistant should only ask for information that cannot be reliably inferred from:
- the repository layout,
- project code,
- test names,
- config files,
- environment profile,
- project docs already in the uploaded package.

## Required private-layer outputs
The adapted project-private layer should include, at minimum:
- adapted `AGENTS.md`
- adapted `START_AUTOMATION.md`
- adapted `docs/mainline/*`
- adapted runbook
- adapted skills if any project-specific names are needed
- initialized reports directory with durable latest outputs and archive directory
- optional watcher helper if long-running jobs are a normal part of the project

## Single-track versus dual-gate adaptation

### Single-track
If the design source does not distinguish scientific and engineering gates, preserve a single-track gate model.

### Science-first dual-gate
If the design source clearly distinguishes scientific and engineering gates, the assistant should:
- preserve that distinction,
- map scientific-gate dependencies to supporting engineering gates,
- keep scientific precedence explicit,
- add overall progression semantics,
- avoid collapsing the two gate types into one undifferentiated gate.

## Deployment-flow preservation rule
The assistant may refine files, merge documents, or reduce document count, but it must preserve the deployment flow of the kit:
- Prompt 1 stays fixed,
- the assistant still performs at most one consolidated confirmation round,
- the assistant still returns an adapted kit package, deployment instructions, and Prompt 2,
- the adapted kit is still deployed at the repository root,
- the first working iteration still starts by entering the repo and pasting Prompt 2 into Codex.

## Conflict-resolution rule
When adapting a new project, the assistant must prefer current code/config/artifact truth over inherited or historical project-private wording.
If a partially structured repository already contains stale state files or stale gate language, the privatized layer must be rendered so that:
- stale path names may be rewritten,
- old PASS judgments may be downgraded or reopened when the formal standard changes,
- smoke-only evidence may not be silently promoted into formal gate PASS.

## Smoke versus formal adaptation rule
The privatized layer should distinguish between:
- smoke / worked-example checks for cheap falsification or debugging, and
- formal gate evaluation for final PASS / FAIL / INCONCLUSIVE judgment.
If the project's real workflow uses both, the assistant should render both tiers explicitly rather than collapsing them into one acceptance path.

## Long-job local-review rule
If a target project will rely on long-running remote training or evaluation jobs and later bounded review depends on synchronized local latest docs, the adapted layer should include semantics for both:
- remote watcher support, and
- a local latest-doc listener that syncs only the small latest docs / summaries needed for review.
The deployment flow does not change; this rule only changes what capabilities the privatized layer must preserve.
