# Environment Profile: gpu4090d

This profile captures the **shared development environment model** proven in the source workflow.
It is suitable for new projects that use the same canonical validation semantics.

## Profile intent
Use this profile when the new project shares:
- the same canonical remote runner concept,
- the same remote validation style,
- the same push / HEAD consistency rule,
- the same style of conda and `PYTHONPATH` environment activation,
- the same low-touch Codex/GPT control model.

## Core semantics
- canonical remote host alias: typically `gpu4090d`
- canonical PASS requires remote `HEAD == intended local commit`
- canonical validation should be driven by a project wrapper script under `tools/`
- local checks are informative only unless the gate explicitly allows local-only acceptance
- bootstrap preflight may be required only when the project-private docs explicitly declare required runner-side directories or generated artifacts

## Assistant adaptation note
When adapting this kit to a new project, the assistant should preserve the environment semantics but remove project-specific names and paths.

## Long-job monitoring note
Projects that use long-running remote jobs may also need a local latest-doc listener when later review depends on synchronized local latest docs rather than direct remote inspection.
