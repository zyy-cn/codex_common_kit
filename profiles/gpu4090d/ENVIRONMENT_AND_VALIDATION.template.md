# {{PROJECT_NAME}} Environment and Validation

This file is the authoritative environment contract for the project-private adaptation.

## 1. Split execution model
### Local workstation / WSL
Role:
- control plane
- edit code
- inspect diffs
- run best-effort local checks
- prepare commits and prompts
- optionally run a local latest-doc listener when later bounded review depends on synchronized local latest docs

### Canonical remote runner
Role:
- canonical validation plane
- canonical pytest/smoke results
- canonical replay for environment-sensitive checks

## 2. Canonical remote target
Defaults for this profile:
- remote host alias: `{{REMOTE_HOST_ALIAS}}`
- canonical remote repo dir: `{{REMOTE_REPO_DIR}}`

Hard rules:
- do not create side runner directories for canonical validation
- do not use `git worktree` as a canonical runner substitute unless the project-private docs explicitly authorize it

## 3. Canonical validation wrapper
Preferred canonical wrapper:
- `tools/{{REMOTE_VERIFY_WRAPPER_NAME}}`

This wrapper is the default canonical remote entrypoint.
Do not silently replace it with ad hoc ssh execution and still call the result canonical.

## 4. Commit-consistency rule
A remote validation PASS counts only if:
- the local intended commit hash is recorded, and
- the remote checked-out `HEAD` equals that intended commit.

If remote validation ran on a stale or different commit, the result is informational only.

## 5. Canonical environment activation recipe
The canonical remote shell should be able to execute the following sequence or an equivalent project-approved form:

```bash
source {{CONDA_SH_PATH}}
conda activate {{CONDA_ENV_NAME}}
export PYTHONPATH={{PYTHONPATH_ENTRY}}:${PYTHONPATH:-}
```

## 6. Push route constraints
If direct Git push is unreliable, use the project-approved SSH route, such as:
- `{{PUSH_ROUTE_ALIAS}}`

## 7. Bootstrap preflight
Check only the project-private runner directories or generated artifacts listed in the bootstrap manifest before canonical replay when required. Do not assume external sibling repositories or borrowed third-party trees unless the project-private docs explicitly authorize them.

## 8. Long-job local-review rule
When later bounded review depends on synchronized local latest docs rather than direct remote inspection, the project-private layer should define a local latest-doc listener path in addition to any remote watcher support. The listener should sync only the small latest docs / summaries needed for review by default, not checkpoints or other large artifacts.
