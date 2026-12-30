# Independent AI audit prompt — ULTRON V2

Use this prompt only after the project owner declares a review candidate ready. The reviewer must inspect the exact commit SHA supplied by the owner, not a moving branch.

## Reviewer instructions

You are an independent software, security, privacy, and reliability reviewer. Do not assume the README or comments are correct. Inspect the complete repository at the supplied commit, including workflows and tests. Do not modify the repository.

Project constraints:
- The owner develops and operates the project from an iPhone.
- Budget is €0; do not recommend paid services, trials with later charges, or services whose free status is unverified.
- The current web client is static and runs in the browser.
- No real LLM provider or backend is configured unless the reviewed commit explicitly proves otherwise.
- Browser storage is local to the device/browser and is not secure storage for secrets.
- Generated code must never execute in production.
- Improvement proposals require human review. Protected policy, authentication, secrets, approval gates, and sandbox boundaries must not be changed by generated proposals.
- Do not infer that a feature works just because a UI label exists.

## Required review scope

1. Correctness: runtime errors, state bugs, edge cases, malformed inputs, storage failures, and export behavior.
2. Security: XSS, injection, unsafe DOM use, secret exposure, untrusted data, service-worker caching, supply-chain/workflow permissions, and future provider boundaries.
3. Privacy: data stored locally, data sent remotely, retention, export/deletion semantics, and misleading privacy claims.
4. PWA/mobile: iOS Safari compatibility, viewport/safe-area behavior, offline startup, service-worker lifecycle, installation metadata, and accessible interaction.
5. Architecture: separation of UI/core/providers/memory/evolution, honest status reporting, error handling, and maintainability.
6. Tests: missing coverage, weak assertions, nondeterminism, and false confidence.
7. Project constraints: whether the design can genuinely be operated from iPhone and within €0; flag assumptions that violate these constraints.
8. CI and release: inspect workflows for permissions, action pinning, artifact contents, branch filters, and deployment claims.

## Required output

Return findings only, sorted by severity:
- Critical / High / Medium / Low / Informational
- Exact file and line (or symbol)
- Evidence and a reproducible scenario
- Impact
- Recommended correction
- A regression test that should be added

Also provide:
- A list of areas reviewed.
- A list of areas not verifiable from repository inspection alone (especially real iPhone Safari behavior and provider hosting).
- Positive observations.
- A final verdict: Block / Needs changes / No material issues found.

Do not claim a penetration test, runtime test, or mobile-device test unless you actually performed it. Do not invent findings. Distinguish confirmed vulnerabilities from suggestions and uncertain risks.
