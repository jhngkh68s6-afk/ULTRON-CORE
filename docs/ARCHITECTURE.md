# ULTRON V2 — Architecture

## Product shape

- **Primary client:** responsive Spanish-language web app/PWA designed for iPhone Safari.
- **Development workflow:** GitHub web interface and repository tools, usable from the iPhone; no computer is required for the initial milestones.
- **Backend:** deferred until a genuinely free, maintainable host or a user-controlled compatible device is available.
- **Persistence:** begin with explicitly user-controlled browser storage only where appropriate; do not store secrets in the client.
- **Model access:** provider interface with explicit capabilities and health checks.
- **Offline:** interface and deterministic core functions remain available without internet.
- **Online:** optional provider adapters may be enabled only after pricing, quotas, privacy, and age eligibility are verified. No paid path may be activated.

## Platform boundary

iPhone Safari is the main client and development access point, not a general-purpose server. Ollama runs on compatible computers or supported server environments; it cannot be installed as a normal native Ollama server on iOS. Therefore:
- Do not claim local Ollama inference on the iPhone.
- Keep the client independent of any particular model host.
- A future Ollama host must expose a deliberately secured connection; never expose an unauthenticated model endpoint to the public internet.
- Do not put provider keys or other secrets in browser JavaScript or Git.

## Proposed modules

1. **Web client** — chat shell, settings, connection status, memory review, evolution proposals.
2. **Core orchestrator** — receives requests, applies policy, routes to capabilities.
3. **Provider manager** — interchangeable local/remote model adapters; no provider credentials in client code.
4. **Memory** — inspectable records with user controls and export.
5. **Skills/tools** — explicit allowlist, typed inputs/outputs, least privilege.
6. **Evolution manager** — records evidence, detects capability gaps, creates proposals and candidate patches.
7. **Validation** — static checks and tests in an isolated candidate workspace.
8. **Approval and versioning** — human approval before merge/promotion; Git history and rollback.

## Model strategy

- The application must clearly report when no model is connected.
- Ollama is a possible provider on a separate compatible host, not an iPhone-native runtime.
- Do not assume that a hosted inference free tier is unlimited, permanent, or available to this user.
- Do not make Aider a production dependency; it is a developer tool.
- Evaluate model licenses and hardware requirements before recommending a model.

## Evolution loop

Observe evidence → classify gap → draft proposal → create candidate in a separate branch → run allowed checks → produce diff and evidence → request user approval → merge. A failed check blocks promotion.

Until an independently reviewed isolation mechanism exists, generated candidate code must not be executed automatically. The first evolution milestone can generate proposals and patches without executing them.

## Resource and deployment limits

- No mandatory Docker, paid hosting, GPU, cloud database, or subscription.
- Prefer static hosting for the first PWA milestone, subject to the host's current terms and limits.
- A static PWA is not a secure backend and cannot keep a private model server running.
- Measure real device compatibility and performance before adding browser-based model inference.
