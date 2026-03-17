#!/usr/bin/env python3
"""Generate low-token derived views from canonical mainline docs.

Outputs:
- docs/mainline/CURRENT_LOOP_BRIEF.md
- docs/mainline/loop_state_latest.json
- docs/mainline/CURRENT_GATE_PACK.md

Anti-drift rule:
- Derived views never override canonical docs.
- If contracts are not machine-extractable, gate pack is emitted in degraded mode and points back to canonical docs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path


def now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def sha256_file(path: Path) -> str:
    if not path.exists():
        return "missing"
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest_sources(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(str(p).encode())
        if p.exists():
            h.update(p.read_bytes())
        else:
            h.update(b"MISSING")
    return h.hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def parse_status(status_md: str) -> dict[str, str]:
    out: dict[str, str] = {}

    patterns = {
        "active_gate": r"^- Active gate:\s*`?([^`\n]+)`?\s*$",
        "active_scientific_gate": r"^- Active scientific gate:\s*`?([^`\n]+)`?\s*$",
        "evidence_tier": r"^- Current evidence tier:\s*`?([^`\n]+)`?\s*$",
        "scientific_status": r"^- Scientific status:\s*`?([^`\n]+)`?\s*$",
        "engineering_status": r"^- Engineering support status:\s*`?([^`\n]+)`?\s*$",
        "overall_status": r"^- Overall progression eligibility:\s*`?([^`\n]+)`?\s*$",
        "listener_status": r"^- Local latest-doc listener status:\s*`?([^`\n]+)`?\s*$",
    }
    for k, pat in patterns.items():
        m = re.search(pat, status_md, flags=re.MULTILINE)
        if m:
            out[k] = m.group(1).strip()

    # Next smallest valid step
    m = re.search(r"## Next smallest valid step\n(.*?)\n\n## Latest evidence", status_md, flags=re.DOTALL)
    if m:
        out["next_step"] = m.group(1).strip()

    # Re-entry condition
    m = re.search(
        r"## Re-entry condition\n(.*?)\n\n## Latest evidence artifact pointers",
        status_md,
        flags=re.DOTALL,
    )
    if m:
        out["reentry_condition"] = m.group(1).strip()

    # Blocker summary (compact)
    m = re.search(r"## Current blockers\n(.*?)\n\n## Canonical environment evidence tracker", status_md, flags=re.DOTALL)
    if m:
        blk = re.sub(r"\s+", " ", m.group(1).strip())
        out["blocker_summary"] = blk[:600]

    return out


def gate_id_from_label(label: str) -> str:
    """Normalize an active gate label into a stable short gate id.

    Examples:
    - "G0 — Environment verification" -> "G0"
    - "S1" -> "S1"
    - "E2 - Engineering" -> "E2"
    """
    label = label.strip()
    if not label:
        return "not-yet-declared"
    # split on common separators, then whitespace
    parts = re.split(r"\s+—\s+|\s+-\s+|\s+", label, maxsplit=1)
    return parts[0].strip() if parts else label


def extract_block(text: str, kind: str, gate: str) -> str | None:
    start = rf"<!--\s*{kind}_START:{re.escape(gate)}\s*-->"
    end = rf"<!--\s*{kind}_END:{re.escape(gate)}\s*-->"
    m = re.search(start + r"(.*?)" + end, text, flags=re.DOTALL)
    return m.group(1).strip() if m else None


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))




def extract_formal_standard(status_md: str, gate_md: str = "") -> str:
    if gate_md:
        parts = extract_sections_numbered(gate_md)
        sec = parts.get("5")
        if sec:
            return re.sub(r"\s+", " ", sec).strip()[:800]
    # Fallback to a compact reminder from canonical global docs when no gate doc formal standard is available.
    m = re.search(r"##\s+2\.\s+Mainline metric priority(.*?)(?:\n##\s+3\.|\Z)", status_md, flags=re.S)
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()[:800]
    return "Read the active gate document and canonical metrics/evidence files."


def required_outputs_list() -> list[str]:
    return [
        "docs/mainline/reports/phase_gate_latest.txt",
        "docs/mainline/reports/acceptance_latest.txt",
        "docs/mainline/reports/evidence_latest.txt",
        "docs/mainline/reports/worked_example_verification_latest.md (if required)",
        "docs/mainline/reports/worked_example_verification_latest.json (if required)",
        "docs/mainline/reports/training_watch_latest.txt (if wait-state/watcher used)",
        "docs/mainline/CURRENT_LOOP_BRIEF.md (regenerate)",
        "docs/mainline/loop_state_latest.json (regenerate)",
        "docs/mainline/CURRENT_GATE_PACK.md (regenerate on gate change)",
    ]

def extract_sections_numbered(md: str) -> dict[str, str]:
    """Extract numbered top-level sections like '## 1. ...'"""
    parts: dict[str, str] = {}
    matches = list(re.finditer(r"^##\s+(\d+)\.\s+(.+?)\s*$", md, flags=re.MULTILINE))
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(md)
        parts[m.group(1)] = md[start:end].strip()
    return parts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=".")
    args = ap.parse_args()

    repo = Path(args.repo_root).resolve()
    mainline = repo / "docs/mainline"
    reports = mainline / "reports"

    # Gate registry (optional but preferred)
    reg_path = mainline / "gates/REGISTRY.json"
    active_gate_path = mainline / "gates/active_gate.json"

    status_path = mainline / "STATUS.md"
    metrics_path = mainline / "METRICS_ACCEPTANCE.md"
    evidence_path = mainline / "EVIDENCE_REQUIREMENTS.md"
    failure_path = mainline / "FAILURE_PLAYBOOK.md"
    constitution_path = mainline / "OPERATING_CONSTITUTION.md"
    plan_path = mainline / "PLAN.md"
    implement_path = mainline / "IMPLEMENT.md"
    env_path = mainline / "ENVIRONMENT_AND_VALIDATION.md"
    codebase_path = mainline / "CODEBASE_MAP.md"
    state_machine_path = mainline / "SUPERVISOR_STATE_MACHINE.md"
    runbook_path = repo / "docs/runbooks/mainline_phase_gate_runbook.md"
    agents_path = repo / "AGENTS.md"
    start_auto_path = repo / "START_AUTOMATION.md"

    recovery_summary_path = mainline / "recovery/RECOVERY_SUMMARY.md"
    prompt_used_latest_path = reports / "prompt_used_latest.md"
    phase_path = reports / "phase_gate_latest.txt"
    acc_path = reports / "acceptance_latest.txt"
    ev_path = reports / "evidence_latest.txt"

    sources = [status_path, metrics_path, evidence_path, failure_path, constitution_path, plan_path, implement_path, env_path, codebase_path, state_machine_path, runbook_path, agents_path, start_auto_path, recovery_summary_path, prompt_used_latest_path, phase_path, acc_path, ev_path]

    # If gate registry exists, include it in the source digest so hot-updated gates invalidate derived views.
    gate_def_path: Path | None = None
    reg: dict | None = None
    active_gate_id_registry: str | None = None
    active_gate_ver_registry: str | None = None
    if reg_path.exists():
        try:
            reg = load_json(reg_path)
            active_gate_id_registry = reg.get("active_scientific_gate")
            if isinstance(reg.get("gates"), dict) and active_gate_id_registry in reg.get("gates", {}):
                ent = reg["gates"][active_gate_id_registry]
                gate_def_path = repo / ent.get("definition_file", "")
                active_gate_ver_registry = ent.get("version")
        except Exception:
            reg = None
    if reg_path.exists():
        sources.append(reg_path)
    if active_gate_path.exists():
        sources.append(active_gate_path)
    if gate_def_path and gate_def_path.exists():
        sources.append(gate_def_path)
    src_digest = digest_sources(sources)

    status_md = read_text(status_path)
    st = parse_status(status_md)
    # Prefer the scientific gate label for registry-backed gate semantics.
    gate_label = st.get("active_scientific_gate") or st.get("active_gate", "not-yet-declared")
    gate_id_status = gate_id_from_label(gate_label)
    # Prefer registry for the active gate id when available, but keep status label for display.
    gate_id = active_gate_id_registry or gate_id_status

    # Build gate pack: prefer registry-backed gate document; fall back to marker-based extraction.
    pack_quality = "degraded"
    pack_body = ""
    if gate_def_path and gate_def_path.exists():
        gate_md = read_text(gate_def_path)
        secs = extract_sections_numbered(gate_md)
        # Keep a compact subset of key sections.
        key_nums = ["1", "2", "4", "5", "6", "7", "8", "9", "10", "11"]
        names = {
            "1": "Purpose",
            "2": "Claim / Control Goal",
            "4": "Smoke Standard",
            "5": "Formal Standard",
            "6": "Required Metrics",
            "7": "Judgment Rule",
            "8": "Evidence Requirements",
            "9": "Out of Scope",
            "10": "Fallback / Next Step Rule",
            "11": "Re-entry Condition",
        }
        parts = []
        for n in key_nums:
            if n in secs and secs[n].strip():
                parts.append(f"## {n}. {names[n]}\n\n{secs[n].strip()}")
        pack_quality = "full" if len(parts) >= 6 else "degraded"
        pack_body = "\n\n".join(parts) if parts else ""
        if not pack_body:
            pack_body = (
                "This pack is in **degraded** mode because the active gate document does not contain expected numbered sections.\n\n"
                f"Gate doc: `{gate_def_path}`\n"
            )
    else:
        metrics_md = read_text(metrics_path)
        evidence_md = read_text(evidence_path)
        contract = extract_block(metrics_md, "GATE_CONTRACT", gate_id)
        evid = extract_block(evidence_md, "GATE_EVIDENCE", gate_id)
        pack_quality = "full" if (contract and evid) else "degraded"
        if pack_quality == "full":
            pack_body = "## Gate goal and acceptance contract\n\n" + contract + "\n\n## Evidence requirements\n\n" + evid
        else:
            pack_body = (
                "This pack is in **degraded** mode because a registry-backed gate doc was not found and machine-extractable blocks were not found.\n\n"
                "Preferred mode: use gate registry + gate docs.\n\n"
                "Fallback mode: add markers in canonical docs:\n\n"
                f"- In `METRICS_ACCEPTANCE.md` add: `<!-- GATE_CONTRACT_START:{gate_id} -->` ... `<!-- GATE_CONTRACT_END:{gate_id} -->`\n"
                f"- In `EVIDENCE_REQUIREMENTS.md` add: `<!-- GATE_EVIDENCE_START:{gate_id} -->` ... `<!-- GATE_EVIDENCE_END:{gate_id} -->`\n\n"
                "Canonical pointers:\n"
                f"- {metrics_path}\n- {evidence_path}\n- {failure_path}\n"
            )

    gate_pack_path = mainline / "CURRENT_GATE_PACK.md"
    header = (
        "# Current Gate Pack (Derived View)\n\n"
        "**Derived view / anti-drift notice:** canonical docs outrank this pack.\n\n"
        f"- generated_at: `{now()}`\n"
        f"- source_digest: `{src_digest}`\n"
        f"- active_gate_id: `{gate_id}`\n"
        f"- active_gate_label: `{gate_label}`\n"
    )
    if gate_def_path and gate_def_path.exists():
        header += f"- active_gate_file: `{str(gate_def_path.relative_to(repo))}`\n"
    if active_gate_ver_registry:
        header += f"- active_gate_version: `{active_gate_ver_registry}`\n"
    header += f"- pack_quality: `{pack_quality}`\n\n"
    gate_pack_path.write_text(header + pack_body + "\n", encoding="utf-8")

    formal_standard = extract_formal_standard(status_md, gate_md if gate_def_path and gate_def_path.exists() else "")
    state_version = sha256_file(status_path)[:12]
    state = {
        "generated_at": now(),
        "source_digest": src_digest,
        "state_version": state_version,
        "active_gate": gate_label,
        "active_gate_id": gate_id,
        "active_gate_file": str(gate_def_path.relative_to(repo)) if gate_def_path and gate_def_path.exists() else "not-yet-declared",
        "active_gate_version": active_gate_ver_registry or "not-yet-declared",
        "gate_registry_version": (reg.get("version") if reg else "absent"),
        "active_scientific_gate": st.get("active_scientific_gate", "not-yet-declared"),
        "evidence_tier": st.get("evidence_tier", "not-yet-declared"),
        "scientific_status": st.get("scientific_status", "not-yet-declared"),
        "engineering_status": st.get("engineering_status", "not-yet-declared"),
        "overall_status": st.get("overall_status", "not-yet-declared"),
        "blocker_summary": st.get("blocker_summary", "not-yet-generated"),
        "next_step": st.get("next_step", "not-yet-declared"),
        "formal_standard_reminder": formal_standard,
        "reentry_condition": st.get("reentry_condition", "not-yet-declared"),
        "listener_status": st.get("listener_status", "not-yet-declared"),
        "current_gate_pack": "docs/mainline/CURRENT_GATE_PACK.md",
        "pack_quality": pack_quality,
        "recovery_mode": "present" if (mainline / "recovery" / "RECOVERY_SUMMARY.md").exists() else "absent",
        "prompt_archive_status": "present" if (reports / "prompt_used_latest.md").exists() else "absent",
    }

    state_json_path = mainline / "loop_state_latest.json"
    state_json_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    brief_path = mainline / "CURRENT_LOOP_BRIEF.md"
    required_outputs = "".join(f"- `{x}`\n" for x in required_outputs_list())
    brief_text = (
        "# Current Loop Brief (Derived View)\n\n"
        "**Derived view / anti-drift notice:** validate before use; canonical docs outrank this view.\n\n"
        f"- generated_at: `{now()}`\n"
        f"- source_digest: `{src_digest}`\n"
        f"- state_version: `{state_version}`\n\n"
        "## Read protocol (default)\n"
        "1) Validate state views: `python tools/validate_state_views.py`\n"
        "2) If OK, read only: `CURRENT_LOOP_BRIEF.md`, `loop_state_latest.json`, `CURRENT_GATE_PACK.md`, plus latest reports.\n"
        "3) If STALE/CONFLICTED, read canonical control plane and regenerate: `python tools/render_state_views.py`.\n\n"
        "## Current gate & tier\n"
        f"- active_gate: `{state['active_gate']}`\n"
        f"- active_scientific_gate: `{state['active_scientific_gate']}`\n"
        f"- evidence_tier: `{state['evidence_tier']}`\n\n"
        "## Current blocker summary\n"
        f"{state['blocker_summary']}\n\n"
        "## Next smallest valid step\n"
        f"{state['next_step']}\n\n"
        "## Formal standard reminder\n"
        f"{formal_standard}\n\n"
        "## Re-entry condition\n"
        f"{state['reentry_condition']}\n\n"
        "## Required outputs this iteration\n"
        f"{required_outputs}\n"
        "## Pointers\n"
        "- constitution: `docs/mainline/OPERATING_CONSTITUTION.md`\n"
        "- canonical status: `docs/mainline/STATUS.md`\n"
        "- gate registry (if enabled): `docs/mainline/gates/REGISTRY.json`\n"
        "- current gate pack: `docs/mainline/CURRENT_GATE_PACK.md`\n"
        "- latest reports: `docs/mainline/reports/*latest*`\n"
        "- recovery summary (if any): `docs/mainline/recovery/RECOVERY_SUMMARY.md`\n"
        "- prompt archive (if any): `docs/mainline/reports/prompt_used_latest.md`\n"
    )
    brief_path.write_text(brief_text, encoding="utf-8")

    print(f"Rendered derived state views for gate_id={gate_id} digest={src_digest[:12]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())