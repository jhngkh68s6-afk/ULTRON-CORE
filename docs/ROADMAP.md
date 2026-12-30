# ULTRON V2 — Roadmap

## Phase 0 — Mobile-first foundation
- [x] Establish a clean V2 branch without deleting the earlier experiment.
- [x] Record €0, mobile-only development, and safety constraints.
- [x] Create the first responsive PWA shell.
- [x] Add install metadata and offline app-shell caching.
- [ ] Verify the static app on iPhone Safari and confirm Pages deployment.

## Phase 1 — Minimal deterministic core
- [x] Typed message creation and normalization contracts.
- [x] Deterministic offline orchestrator and honest unavailable-provider state.
- [x] Basic unit tests for message normalization, intent classification, and safe fallback behavior.
- [ ] Add broader browser-level tests and accessibility checks.

## Phase 2 — Model providers
- [x] Define a provider protocol and unavailable-provider implementation.
- [ ] Research a viable inference route that can be managed entirely from iPhone and costs €0.
- [ ] Add a secured Ollama adapter only if a compatible host becomes available.
- [ ] Test connection failures, timeouts, malformed responses, and provider health reporting.
- [ ] Verify model license, hardware requirements, pricing, privacy, and age eligibility before enabling any provider.
- [ ] Keep deterministic/offline features usable when no model is connected.

## Phase 3 — Memory and mobile interface
- [x] Responsive Spanish PWA interface and functional basic chat.
- [x] Local conversation persistence with export and deletion controls.
- [x] Local-only storage behavior; handle unavailable browser storage safely.
- [x] Offline service-worker cache for the app shell and modules.
- [ ] Browser-level validation on iPhone Safari, including install and offline restart.
- [ ] Authentication and secure backend connection if a backend is introduced.

## Phase 4 — Skills and tools
- [ ] Typed, allowlisted skills.
- [ ] Permission model and audit trail.
- [ ] Tool timeouts, input validation, and error handling.
- [ ] Tests for denied permissions and malformed tool inputs.

## Phase 5 — Supervised evolution
- [x] Local register for user-entered improvement proposals.
- [x] Proposal status, risk field, export, and explicit no-execution policy.
- [ ] Evidence-based automatic capability-gap reports.
- [ ] AI-generated improvement proposals with expected benefit and risk.
- [ ] Candidate patch generation in a separate branch.
- [ ] Static validation and test reports for generated candidates.
- [ ] Human approval before merge.
- [ ] Rollback and version history.
- [ ] Protected policy, secrets, permissions, and approval gates cannot be changed by generated patches.

## Phase 6 — Isolated candidate execution
- [ ] Threat model and isolation design review.
- [ ] Verify filesystem, process, network, CPU, memory, and time boundaries.
- [ ] Add adversarial tests for escape attempts and unsafe changes.
- [ ] Enable candidate execution only after independent review.
- [ ] If safe isolation cannot be provided within the €0/mobile-only constraints, keep candidate execution disabled.

## Phase 7 — First independent audit
- [ ] Freeze a review candidate and record its commit SHA.
- [ ] Ask an independent AI reviewer to inspect architecture, code, tests, security, privacy, and mobile compatibility.
- [ ] Collect findings with severity, affected file/line, reproduction evidence, and suggested fix.
- [ ] Verify each finding; reject false positives with a written reason.
- [ ] Fix confirmed issues and add regression tests.
- [ ] Re-run the complete test suite.

## Phase 8 — Second independent audit
- [ ] Freeze a new commit after the first audit fixes.
- [ ] Use a different independent AI reviewer where available.
- [ ] Repeat finding triage, correction, regression tests, and full validation.
- [ ] Continue additional rounds if material issues remain.
- [ ] Never claim an external audit happened unless an actual reviewer inspected the exact commit.

## Phase 9 — Release hardening
- [ ] Backup/restore, update strategy, and recovery drills.
- [ ] Security and privacy review.
- [ ] Performance tests on target iPhone and any selected model host.
- [ ] Document known limitations and unresolved risks.
- [ ] Verify the deployed build matches the audited commit.

## Release rule

A phase is complete only when its acceptance criteria are met and evidence is recorded. A green test suite does not prove security isolation or model correctness. An external AI review is additional evidence, not a security certification. A release must not be described as fully functional while its model provider or required hosting remains unavailable.
