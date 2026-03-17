# {{PROJECT_NAME}} Codebase Map

This file maps the project repository to the automation control plane.

## Top-level code domains
{{CODEBASE_DOMAINS}}

## Mainline entrypoint policy
If multiple code paths exist, the active one must be declared in `STATUS.md`; it must not be chosen ad hoc from historical code variety.

## Evidence-producing entrypoint policy
For each active gate, the authoritative scripts, tests, or notebooks that produce the required evidence pack should be identifiable from this map or explicitly recorded in `STATUS.md`.
