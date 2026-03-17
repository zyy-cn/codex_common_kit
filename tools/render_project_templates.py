#!/usr/bin/env python3
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def render_text(text: str, values: dict[str, str]) -> str:
    def repl(match: re.Match[str]) -> str:
        key = match.group(1)
        return str(values.get(key, match.group(0)))
    return PLACEHOLDER_RE.sub(repl, text)


def render_file(src: Path, dst: Path, values: dict[str, str]) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")
    dst.write_text(render_text(text, values), encoding="utf-8")


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print("usage: render_project_templates.py <template-root> <values.json> <target-root>")
        return 2
    template_root = Path(argv[1]).resolve()
    values = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
    target_root = Path(argv[3]).resolve()

    # Render markdown templates
    for src in template_root.rglob("*.template.md"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.md", ".md"))
        render_file(src, target_root / out_rel, values)

    # Render json templates
    for src in template_root.rglob("*.template.json"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.json", ".json"))
        render_file(src, target_root / out_rel, values)

    # Render txt templates
    for src in template_root.rglob("*.template.txt"):
        rel = src.relative_to(template_root)
        out_rel = Path(str(rel).replace(".template.txt", ".txt"))
        render_file(src, target_root / out_rel, values)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
