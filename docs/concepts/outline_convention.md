# Outline Convention

This kit assumes that each new project provides an authoritative project outline by default.

## Required default location
- `docs/outline/`

## Assistant behavior
During project intake, the assistant must:
1. inspect `docs/outline/` first,
2. identify the authoritative outline file,
3. use that outline as the primary design source for rendering the project-private mainline layer,
4. determine from that outline whether the project uses a single-track gate model or science-first dual-gate model,
5. use that outline to derive mainline objective, gate ordering, acceptance priorities, default-off scope, terminal-gate definition, and any scientific-to-engineering dependency mapping,
6. fall back to README, docs, code, tests, and scripts only if the outline is missing or insufficient,
7. use the single minimal confirmation exchange only when the outline is ambiguous or underspecified.

## Why this matters
The outline is the most reliable source for:
- mainline objective,
- gate ordering,
- acceptance priorities,
- default-off scope,
- terminal-gate definition,
- scientific versus engineering gate semantics when applicable.

## Recommended project practice
- keep one primary outline file in `docs/outline/`
- if multiple outline files exist, label one clearly as authoritative
- if the project uses scientific and engineering gates, name them explicitly in the outline instead of leaving the distinction implicit
