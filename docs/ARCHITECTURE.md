# ULTRON V2 — Architecture

## Product shape

- **Backend:** Python 3.11+; small modular service.
- **Client:** responsive web interface/PWA in Spanish, designed for iPhone Safari.
- **Persistence:** SQLite initially; local data by default.
- **Model access:** provider interface with explicit capabilities and health checks.
- **Offline:** deterministic core functions and local provider remain available without internet.
- **Online:** optional provider adapters may be enabled only after pricing, quotas, privacy, and age eligibility are verified. No paid path may be activated.

## Proposed modules

1. **Core orchestrator** — receives requests, applies policy, routes to capabilities.
2. **Provider manager** — interchangeable local/remote model adapters; no provider credentials in client code.
3. **Memory** — inspectable local records with user controls and export.
4. **Skills/tools** — explicit allowlist, typed inputs/outputs, least privilege.
5. **Evolution manager** — records evidence, detects capability gaps, creates proposals and candidate patches.
6. **Validation** — static checks and tests in an isolated candidate workspace.
7. **Approval and versioning** — human approval before merge/promotion; Git history and rollback.
8. **Web client** — chat, settings, memory review, evolution proposals, test reports.

## Model strategy

- The application must work without any hosted model.
- Local inference is an optional runtime, not a promise of high performance on the available i3/8 GB laptop.
- Start by benchmarking a small quantized model before selecting one. If it is too slow or unstable, keep deterministic functions usable and defer LLM-heavy features.
- Aider may be evaluated as a developer tool for code changes, but it is not a production dependency.
- NVIDIA Nemotron may be evaluated only if a genuinely free, currently available option is verified; do not assume free tiers are unlimited or permanent.
- Google Antigravity is not a project dependency.

## Evolution loop

Observe evidence → classify gap → draft proposal → create candidate in a separate branch/worktree → run allowed checks → produce diff and evidence → request user approval → merge. A failed check blocks promotion.

Until an independently reviewed isolation mechanism exists, generated candidate code must not be executed automatically. The first evolution milestone can generate proposals and patches without executing them.

## Resource limits

Keep baseline services lightweight. No mandatory Docker, large local model, GPU, cloud database, or paid hosting. Measure memory, CPU, startup time, and response latency on the actual laptop before adding components.
