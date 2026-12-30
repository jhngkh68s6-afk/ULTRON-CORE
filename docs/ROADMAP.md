# ULTRON V2 — Roadmap

## Phase 0 — Mobile-first foundation
- [x] Establish a clean V2 branch without deleting the earlier experiment.
- [x] Record €0, mobile-only development, and safety constraints.
- [ ] Create the first responsive PWA shell.
- [ ] Add install metadata and offline app-shell caching.
- [ ] Verify the static app on iPhone Safari.

## Phase 1 — Minimal deterministic core
- [ ] Typed request/response contracts.
- [ ] Deterministic orchestrator and honest unavailable-provider state.
- [ ] Explicit capability registry and permission checks.
- [ ] Structured logs without secrets or unnecessary personal data.

## Phase 2 — Model providers
- [ ] Define a provider protocol and fake provider for tests.
- [ ] Research a viable Ollama host that does not require paid services.
- [ ] Add a secured Ollama adapter only when a compatible host exists.
- [ ] Test connection failures, timeouts, and provider health reporting.
- [ ] Verify model license and hardware requirements.

## Phase 3 — Memory and mobile interface
- [ ] User-controlled memory with inspect/export/delete controls.
- [ ] Responsive Spanish PWA.
- [ ] Authentication and secure backend connection if a backend is introduced.
- [ ] Offline behavior and reconnection tests.

## Phase 4 — Skills and tools
- [ ] Typed, allowlisted skills.
- [ ] Permission model and audit trail.
- [ ] Tool timeouts, input validation, and error handling.

## Phase 5 — Supervised evolution
- [ ] Evidence-based capability-gap reports.
- [ ] Improvement proposals with expected benefit and risk.
- [ ] Candidate patch generation in a separate branch.
- [ ] Static validation and test reports.
- [ ] Human approval before merge.
- [ ] Rollback and version history.

## Phase 6 — Isolated candidate execution
- [ ] Threat model and isolation design review.
- [ ] Verify filesystem, process, network, CPU, memory, and time boundaries.
- [ ] Add adversarial tests for escape attempts and unsafe changes.
- [ ] Enable candidate execution only after independent review.

## Phase 7 — Hardening
- [ ] Backup/restore, update strategy, and recovery drills.
- [ ] Security and privacy review.
- [ ] Performance tests on target iPhone and any selected model host.
- [ ] Document known limitations.

## Release rule

A phase is complete only when its acceptance criteria are met and evidence is recorded. A green test suite does not prove security isolation or model correctness.
