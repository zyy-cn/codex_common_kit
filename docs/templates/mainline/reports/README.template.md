# {{PROJECT_NAME}} Mainline Reports

This directory stores durable control-plane outputs for bounded automation loops.

## Standard latest files
- `phase_gate_latest.txt`
- `acceptance_latest.txt`
- `evidence_latest.txt`
- `worked_example_verification_latest.md`
- `worked_example_verification_latest.json`
- `training_watch_latest.txt` when watcher support is used
- `mainline_terminal_summary.txt`
- `supervisor_prompt_latest.txt`

## Archive policy
Timestamped historical copies belong under `archive/`.

## Purpose
A new session should be able to reconstruct both:
- what decision was made, and
- what evidence justified that decision.

## Long-job monitoring notes
When a project uses long-running remote jobs and later review depends on synchronized local latest docs, the local latest-doc listener should update only the small latest docs / summaries needed for review by default, not checkpoints or other large artifacts.
