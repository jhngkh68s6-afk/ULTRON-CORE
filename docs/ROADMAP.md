# ULTRON V2 — Roadmap

## Phase 0 — Foundation
- [ ] Confirm product requirements and threat model.
- [ ] Establish Python environment, formatting, typing, and test conventions.
- [ ] Add CI that runs deterministic tests.
- [ ] Record the clean V2 baseline.

## Phase 1 — Minimal core
- [ ] Typed request/response contracts.
- [ ] Core orchestrator with deterministic fallback.
- [ ] Explicit capability registry and permission checks.
- [ ] Structured logs without secrets or unnecessary personal data.

## Phase 2 — Model providers
- [ ] Provider protocol and fake provider for tests.
- [ ] Local provider proof of concept.
- [ ] Benchmark model size and latency on the i3/8 GB machine.
- [ ] Optional online adapter only after free-use and privacy verification.

## Phase 3 — Memory and mobile interface
- [ ] Local SQLite memory with inspect/export/delete controls.
- [ ] Responsive Spanish PWA.
- [ ] Phone-to-laptop local-network connection with authentication.
- [ ] Offline behavior and reconnection tests.

## Phase 4 — Skills and tools
- [ ] Typed, allowlisted skills.
- [ ] Permission model and audit trail.
- [ ] Tool timeouts, input validation, and error handling.

## Phase 5 — Supervised evolution
- [ ] Evidence-based capability-gap reports.
- [ ] Improvement proposals with expected benefit and risk.
- [ ] Candidate patch generation in a separate branch/worktree.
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
- [ ] Performance tests on target hardware.
- [ ] Document known limitations.

## Release rule

A phase is complete only when its acceptance criteria are met and evidence is recorded. A green test suite does not prove security isolation or model correctness.
