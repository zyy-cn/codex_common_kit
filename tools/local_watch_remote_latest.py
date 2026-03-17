#!/usr/bin/env python3
"""Poll remote completion markers and sync only small latest docs / summary files.

This helper is intentionally conservative:
- it polls remote state over ssh,
- it synchronizes only explicitly listed small files,
- it writes a local listener report and optional state json,
- it exits when the remote state is completed or failed,
- it does not pull checkpoints or other large artifacts by default.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any


def now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def path_from_manifest(raw: str | None, manifest_dir: Path) -> Path | None:
    if not raw:
        return None
    p = Path(raw)
    return p if p.is_absolute() else (manifest_dir / p)


def shell_quote(text: str) -> str:
    return "'" + text.replace("'", "'\\''") + "'"


def remote_exists(host: str, remote_path: str) -> bool:
    cp = subprocess.run(["ssh", host, f"test -e {shell_quote(remote_path)}"], capture_output=True, text=True)
    return cp.returncode == 0


def remote_contains(host: str, remote_path: str, pattern: str) -> bool:
    quoted_remote = shell_quote(remote_path)
    quoted_pattern = shell_quote(pattern)
    cmd = (
        "python - <<'PY'\n"
        "from pathlib import Path\n"
        f"p = Path({quoted_remote})\n"
        f"pattern = {quoted_pattern}\n"
        "text = p.read_text(encoding='utf-8', errors='ignore') if p.exists() else ''\n"
        "print('1' if pattern in text else '0')\n"
        "PY"
    )
    cp = subprocess.run(["ssh", host, cmd], capture_output=True, text=True)
    return cp.returncode == 0 and cp.stdout.strip().endswith("1")


def rsync_or_scp(host: str, remote_path: str, local_path: Path) -> tuple[bool, str]:
    local_path.parent.mkdir(parents=True, exist_ok=True)
    rsync = shutil.which("rsync")
    if rsync:
        cp = subprocess.run([rsync, "-az", f"{host}:{remote_path}", str(local_path)], capture_output=True, text=True)
        if cp.returncode == 0:
            return True, "rsync"
    cp = subprocess.run(["scp", f"{host}:{remote_path}", str(local_path)], capture_output=True, text=True)
    return cp.returncode == 0, "scp"


def render_report(manifest_path: Path, state: str, reason: str, synced: list[dict[str, str]]) -> str:
    lines = [
        f"timestamp: {now()}",
        f"manifest: {manifest_path}",
        f"state: {state}",
        f"reason: {reason}",
        "",
        "synced_files:",
    ]
    if not synced:
        lines.append("- none")
    else:
        for item in synced:
            lines.append(f"- remote: {item['remote']}")
            lines.append(f"  local: {item['local']}")
            lines.append(f"  method: {item['method']}")
    return "\n".join(lines) + "\n"


def evaluate_remote(manifest: dict[str, Any]) -> tuple[str, str]:
    host = manifest["remote_host"]
    watch = manifest.get("watch", {})
    for rp in watch.get("fail_if_any_exist", []):
        if remote_exists(host, rp):
            return "failed", f"failure marker exists: {rp}"
    for rp in watch.get("all_exist", []):
        if not remote_exists(host, rp):
            return "running", "waiting for required remote artifact paths"
    for spec in watch.get("all_contains", []):
        if not remote_contains(host, spec["path"], spec["pattern"]):
            return "running", f"waiting for pattern in {spec['path']}"
    return "completed", "all remote completion conditions satisfied"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--poll-seconds", type=int, default=None)
    ap.add_argument("--once", action="store_true")
    args = ap.parse_args()

    manifest_path = Path(args.manifest).resolve()
    manifest_dir = manifest_path.parent
    manifest = read_json(manifest_path)
    poll_seconds = args.poll_seconds or int(manifest.get("poll_seconds", 120))
    report_path = path_from_manifest(manifest.get("report_path"), manifest_dir) or (manifest_dir / "local_listener_latest.txt")
    state_json_path = path_from_manifest(manifest.get("state_json_path"), manifest_dir)

    while True:
        manifest = read_json(manifest_path)
        state, reason = evaluate_remote(manifest)
        synced: list[dict[str, str]] = []
        if state in {"completed", "failed"} or manifest.get("sync_while_running", False):
            for item in manifest.get("sync_files", []):
                remote_path = item["remote"]
                local_path = path_from_manifest(item["local"], manifest_dir)
                if local_path is None:
                    continue
                ok, method = rsync_or_scp(manifest["remote_host"], remote_path, local_path)
                if ok:
                    synced.append({"remote": remote_path, "local": str(local_path), "method": method})
        report = render_report(manifest_path, state, reason, synced)
        write_text(report_path, report)
        if state_json_path:
            write_text(
                state_json_path,
                json.dumps(
                    {
                        "timestamp": now(),
                        "state": state,
                        "reason": reason,
                        "synced_count": len(synced),
                        "manifest": str(manifest_path),
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
            )
        if args.once or state in {"completed", "failed"}:
            return 0 if state == "completed" else 1
        time.sleep(max(5, poll_seconds))


if __name__ == "__main__":
    sys.exit(main())
