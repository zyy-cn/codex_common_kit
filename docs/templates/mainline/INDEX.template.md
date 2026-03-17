# {{PROJECT_NAME}} Mainline Automation Index

This directory is the **authoritative execution source** for document-driven automation.
It is designed to operate without any old workflow documents.

Read order:
1. `PLAN.md`
2. `IMPLEMENT.md`
3. `STATUS.md`
4. `METRICS_ACCEPTANCE.md`
5. `EVIDENCE_REQUIREMENTS.md`
6. `FAILURE_PLAYBOOK.md`
7. `ENVIRONMENT_AND_VALIDATION.md`
8. `CODEBASE_MAP.md`
9. `SUPERVISOR_STATE_MACHINE.md`
10. `../runbooks/mainline_phase_gate_runbook.md`
{{OPTIONAL_INDEX_LINES}}

These files replace old workflow control docs. Historical memos, handoffs, task packs, and old workflow READMEs are not authoritative under this kit. Smoke / worked-example evidence may still be useful, but it does not count as formal gate PASS unless `METRICS_ACCEPTANCE.md` explicitly says so.

## Compact execution-source summary
- Design source: {{DESIGN_SOURCE_DESCRIPTION}}
- Execution source: `docs/mainline/*`
- Repo rules: `AGENTS.md`
- Repeatable workflows: `.agents/skills/*`
- Mainline objective: {{MAINLINE_OBJECTIVE}}
- Gate mode: `{{GATE_MODE}}`
