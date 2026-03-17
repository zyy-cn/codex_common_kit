# Prompt 1 — Standard New Project Intake Prompt (Fixed)

Use this prompt **unchanged** when you upload:
- this kit package, and
- a new project code package.

```text
Read the uploaded workflow kit first, starting from:
- KIT_ENTRYPOINT.md
- README.md
- docs/concepts/*
- profiles/gpu4090d/*
- prompts/*
- docs/templates/*

Then inspect the uploaded new project code package.

Your task is to adapt the generic workflow kit into a project-private kit for the uploaded project.

Rules:
1. Infer everything you can from the kit and the project code before asking me anything.
2. Ask me for only one consolidated round of minimal confirmation information, and only for information you cannot reliably infer.
3. After I reply once, generate:
   - the project-private adapted kit package,
   - deployment instructions,
   - and the project-specific first-run Prompt 2.
4. Do not ask me to manually edit Prompt 2.
5. Do not change the deployment flow of the kit.
6. Ensure the adapted kit preserves the same interaction and control model as the source workflow:
   - document-driven control plane,
   - skills-based gate checking and acceptance,
   - supervisor-driven bounded loops,
   - canonical validation semantics,
   - terminal-mode stop and bounded terminal revalidation.
7. If the uploaded outline defines scientific and engineering gates separately, preserve that distinction and make scientific gates higher priority than engineering gates.
8. Preserve the distinction between smoke/worked-example evidence and formal gate evidence; do not let smoke-only evidence silently count as formal PASS unless the privatized acceptance contract explicitly allows it.
9. If a required step depends on a long-running training or evaluation job, adapt the project-private layer so that it uses durable wait-state handling rather than chat-based waiting.
10. If later bounded review will depend on synchronized local latest docs, include local latest-doc listener semantics in the privatized layer in addition to any remote watcher support.
11. If the target project is a mid-project cold start and archive/latest/handoff docs exist, restore progress context from them before rendering the private layer (context only; executable truth still wins).
12. If the project will need mid-project cold starts, include optional prompt provenance and recovery tooling hooks in the privatized layer without changing the deployment flow.
```

## Default input convention

When using this prompt in a future project-intake scenario, assume the new project provides its outline by default under:

- `docs/outline/`

The assistant must inspect `docs/outline/` before inferring project-private gates from other materials.

When adapting the project-private layer, include an explicit evidence-backed gate model and an `EVIDENCE_REQUIREMENTS.md` file in the rendered mainline docs.


## Gate registry framework (hot-updatable gates)
During privatization, render an initial gate registry under `docs/mainline/gates/`:
- `REGISTRY.json` (authoritative running gate semantics)
- `active_gate.json`
- at least one initial scientific gate doc under `gates/scientific/`

The outline remains a goal layer. Do not bind future running gate semantics to outline prose.
The private layer must support hot-updating gates post-deployment without re-adapting the kit.

