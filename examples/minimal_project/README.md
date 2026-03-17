# Minimal Example Project Answers

This directory contains example inputs for self-serve bootstrap.

Files:
- `project_answers.example.json`: example values for rendering the project-private layer.
- `training_watch_manifest.example.json`: example manifest for `tools/watch_training_job.py` when a project uses durable wait-state and optional remote watcher support.
- `local_latest_listener_manifest.example.json`: example manifest for `tools/local_watch_remote_latest.py` when later review depends on synchronized local latest docs.

The assistant-assisted path is recommended for real projects because the assistant can infer most project-private values directly from the uploaded code package and only ask you for one minimal confirmation round.
