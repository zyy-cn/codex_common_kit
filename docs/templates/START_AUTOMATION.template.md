# Start {{PROJECT_NAME}} Automation

Deploy this kit at the **repository root** of a clean `{{PROJECT_SLUG}}` code checkout.

Required paths after deployment:
- `AGENTS.md`
- `.codex/config.toml`
- `docs/mainline/*`, including `EVIDENCE_REQUIREMENTS.md`
- `.agents/skills/mainline-phase-gate-check/SKILL.md`
- `.agents/skills/mainline-eval-acceptance/SKILL.md`
- optional but recommended: `.agents/skills/mainline-supervisor/SKILL.md`
- optional but recommended for long-running jobs: `tools/watch_training_job.py`
- optional but recommended when later review depends on synchronized local latest docs: `tools/local_watch_remote_latest.py`

## First run
From the repo root:

```bash
codex
```

Then paste the project-specific Prompt 2 generated during adaptation.

## Important
Do not assume the environment is inherited correctly until `G0` records:
- canonical runner facts,
- wrapper availability,
- bootstrap preflight evidence,
- remote HEAD consistency evidence,
- the required G0 evidence bundle and worked example defined in `docs/mainline/EVIDENCE_REQUIREMENTS.md`.

## Deployment-flow guarantee
This kit version does not change the deployment flow:
- deploy at repo root,
- start Codex from repo root,
- paste Prompt 2,
- begin the first bounded iteration.
