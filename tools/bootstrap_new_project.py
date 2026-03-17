#!/usr/bin/env python3
"""Bootstrap a new project-private layer from this kit.

This script is optional. The assistant-assisted flow is the recommended path.
"""
from __future__ import annotations
import argparse
import json
import shutil
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "docs/templates"
PROFILES = ROOT / "profiles"
SKILLS = ROOT / ".agents/skills"
CODEX = ROOT / ".codex"
TOOLS = ROOT / "tools"
PLACEHOLDER_RE = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def render_text(text: str, values: dict[str, str]) -> str:
    def repl(match: re.Match[str]) -> str:
        key = match.group(1)
        return str(values.get(key, match.group(0)))
    return PLACEHOLDER_RE.sub(repl, text)


def render_template_file(src: Path, dst: Path, values: dict[str, str]) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")
    dst.write_text(render_text(text, values), encoding="utf-8")




def gate_id_from_label(label: str) -> str:
    label = (label or '').strip()
    if not label:
        return 'G0'
    parts = re.split(r"\s+—\s+|\s+-\s+|\s+", label, maxsplit=1)
    return parts[0].strip() if parts else label


def patch_initial_gate_registry(target: Path, values: dict[str, str]) -> None:
    mainline = target / 'docs/mainline'
    reg_path = mainline / 'gates/REGISTRY.json'
    active_path = mainline / 'gates/active_gate.json'
    sci_label = str(values.get('INITIAL_ACTIVE_SCIENTIFIC_GATE', values.get('INITIAL_ACTIVE_GATE', 'G0')) )
    sci_id = str(values.get('INITIAL_ACTIVE_SCIENTIFIC_GATE_ID', gate_id_from_label(sci_label)))
    eng_raw = values.get('INITIAL_ACTIVE_ENGINEERING_GATE_IDS_JSON', '[]')
    try:
        eng_ids = json.loads(eng_raw) if isinstance(eng_raw, str) else eng_raw
    except Exception:
        eng_ids = []
    stage = str(values.get('INITIAL_ACTIVE_STAGE', 'Stage0'))
    gate_ver = str(values.get('INITIAL_ACTIVE_GATE_VERSION', 'v1'))
    reg_ver = str(values.get('INITIAL_GATE_REGISTRY_VERSION', gate_ver))
    ev_tier = str(values.get('INITIAL_EVIDENCE_TIER', 'formal'))
    reentry = str(values.get('INITIAL_REENTRY_CONDITION', 'not-yet-declared'))

    sci_dir = mainline / 'gates/scientific'
    sci_dir.mkdir(parents=True, exist_ok=True)
    gate_file = sci_dir / f'{sci_id}.md'
    if not gate_file.exists():
        template = (ROOT / 'docs/templates/mainline/gates/_GATE_TEMPLATE.template.md').read_text(encoding='utf-8')
        text = template.replace('gate_id: S1', f'gate_id: {sci_id}')
        text = text.replace('status: active', 'status: active')
        text = text.replace('stage: Stage1', f'stage: {stage}')
        text = text.replace('# S1 — not-yet-declared', f'# {sci_id} — {sci_label}')
        text = text.replace('registry_last_updated: not-yet-declared', f'registry_last_updated: {reg_ver}')
        gate_file.write_text(text, encoding='utf-8')

    reg = {
        'version': reg_ver,
        'active_scientific_gate': sci_id,
        'active_engineering_gates': eng_ids if isinstance(eng_ids, list) else [],
        'gates': {
            sci_id: {
                'type': 'scientific',
                'enabled': True,
                'status': 'active',
                'stage': stage,
                'depends_on': [],
                'definition_file': f'docs/mainline/gates/scientific/{sci_id}.md',
                'version': gate_ver,
                'supersedes': [],
                'replaced_by': []
            }
        }
    }
    reg_path.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    active = {
        'active_scientific_gate': sci_id,
        'active_engineering_gates': eng_ids if isinstance(eng_ids, list) else [],
        'evidence_tier': ev_tier,
        'formal_standard_version': gate_ver,
        'active_gate_version': gate_ver,
        'reentry_condition': reentry,
        'notes': ''
    }
    active_path.write_text(json.dumps(active, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def render_template_tree(template_root: Path, target_root: Path, values: dict[str, str]) -> None:
    # markdown templates
    for src in template_root.rglob("*.template.md"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.md", ".md"))
        render_template_file(src, target_root / out_rel, values)

    # json templates
    for src in template_root.rglob("*.template.json"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.json", ".json"))
        render_template_file(src, target_root / out_rel, values)

    # txt templates
    for src in template_root.rglob("*.template.txt"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.txt", ".txt"))
        render_template_file(src, target_root / out_rel, values)


def copy_if_missing(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target-repo", required=True)
    ap.add_argument("--project-answers", required=True)
    ap.add_argument("--profile", default="gpu4090d")
    args = ap.parse_args()

    target = Path(args.target_repo).resolve()
    answers_path = Path(args.project_answers).resolve()
    values = json.loads(answers_path.read_text(encoding="utf-8"))

    if not target.exists():
        raise SystemExit(f"target repo does not exist: {target}")

    for name in ["AGENTS.template.md", "START_AUTOMATION.template.md"]:
        src = TEMPLATES / name
        if src.exists():
            render_template_file(src, target / name.replace(".template.md", ".md"), values)

    if (TEMPLATES / "mainline").exists():
        render_template_tree(TEMPLATES / "mainline", target / "docs/mainline", values)

    if (TEMPLATES / "runbooks").exists():
        render_template_tree(TEMPLATES / "runbooks", target / "docs/runbooks", values)

    profile_root = PROFILES / args.profile
    if not profile_root.exists():
        raise SystemExit(f"unknown profile: {args.profile}")
    render_template_tree(profile_root, target / "docs/mainline", values)

    copy_if_missing(SKILLS, target / ".agents/skills")
    copy_if_missing(CODEX / "config.toml", target / ".codex/config.toml")
    copy_if_missing(TOOLS / "run_mainline_loop.py", target / "tools/run_mainline_loop.py")
    copy_if_missing(TOOLS / "watch_training_job.py", target / "tools/watch_training_job.py")
    copy_if_missing(TOOLS / "local_watch_remote_latest.py", target / "tools/local_watch_remote_latest.py")
    copy_if_missing(TOOLS / "validate_state_views.py", target / "tools/validate_state_views.py")
    copy_if_missing(TOOLS / "validate_gate_registry.py", target / "tools/validate_gate_registry.py")
    copy_if_missing(TOOLS / "archive_execution_prompt.py", target / "tools/archive_execution_prompt.py")
    copy_if_missing(TOOLS / "recover_project_context_from_archive.py", target / "tools/recover_project_context_from_archive.py")
    copy_if_missing(TOOLS / "render_state_views.py", target / "tools/render_state_views.py")
    copy_if_missing(TOOLS / "render_gate_pack.py", target / "tools/render_gate_pack.py")
    copy_if_missing(TOOLS / "remote_verify_project.sh", target / "tools/remote_verify_project.sh")
    copy_if_missing(TOOLS / "check_canonical_runner_bootstrap_links.py", target / "tools/check_canonical_runner_bootstrap_links.py")

    (target / "docs/mainline/reports/archive").mkdir(parents=True, exist_ok=True)
    (target / "docs/mainline/recovery").mkdir(parents=True, exist_ok=True)
    (target / "docs/mainline/gates/scientific").mkdir(parents=True, exist_ok=True)
    (target / "docs/mainline/gates/engineering").mkdir(parents=True, exist_ok=True)
    (target / "docs/mainline/gates/history").mkdir(parents=True, exist_ok=True)
    patch_initial_gate_registry(target, values)
    print(f"Bootstrapped project-private workflow layer into: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
