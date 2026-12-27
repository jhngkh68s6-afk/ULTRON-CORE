# Demo 001 — implementation specification

## Scope

This demo is intended to establish the foundations for a measurable evolution cycle:
1. Detect a missing capability.
2. Describe the capability as a task/specification.
3. Produce a candidate skill in an isolated workspace.
4. Evaluate it independently.
5. Preserve it only after successful evaluation and human approval.

A working baseline skill is not evidence of autonomous self-programming. Demo 001 is not intended to demonstrate autonomous modification of the core, unsupervised operation, or protection against advanced attackers.

## Public repository responsibilities

The public `ULTRON-CORE` repository contains:
- Core contracts and dispatcher.
- Explicit registry of approved skills.
- Public skill specifications and public tests.
- General CI for trusted repository code.

It must not contain private evaluation cases, API keys, tokens, credentials, or personal data.

## Private evaluator responsibilities

A separate private `ULTRON-EVAL` repository is required before candidate code execution is implemented. It should contain:
- Protected evaluation workflow.
- Attempt accounting and task limits.
- Evaluation gate and candidate SHA validation.
- Private test-case generation and reference solutions.
- Container runner and evaluation orchestration.

The private repository does not yet exist. No candidate code execution is enabled until it exists and its workflow is reviewed.

## Hidden-test policy

- Generate fresh private cases per evaluation, alongside fixed edge cases.
- Limit each task to at most three attempts, with accounting in the private evaluator rather than per branch or PR.
- Return only a coarse pass/fail result to the candidate-generation loop.
- Keep diagnostic details and private cases out of candidate-visible logs.
- The owner manually triggers the evaluator in this initial demo.

These controls reduce leakage; they are not a formal guarantee against a determined attacker.

## Runner constraints

The evaluator must validate the candidate commit and restrict changes to the task's approved skill directory. Reject symlinks and unexpected paths.

Candidate code should run in a disposable container with:
- Network disabled.
- Read-only root filesystem.
- Dropped Linux capabilities and no-new-privileges.
- Non-root user.
- CPU, memory, process, storage and time limits.
- Read-only mounts for skill and harness.
- Bounded stdin/stdout.
- Container termination on timeout.

The evaluator and its trusted workflow must not be modifiable by candidate code. Do not expose host credentials, GitHub tokens, Docker socket, production data, or model-provider secrets to the candidate.

GitHub-hosted runners and Docker hardening are defense-in-depth, not a perfect security boundary. Reassess before accepting untrusted or public contributions.

## Phase 2 — improving an existing skill

Compare current and candidate versions on the same fresh evaluation batch:
- Define the target improvement before evaluation.
- Require improvement above a predeclared threshold.
- Require no regressions on cases the current version passes.
- Retain previous public tests.
- For performance targets, use repeated measurements and compare medians; require a meaningful threshold (initial proposal: 20%).
- Preserve each accepted version as a commit and revert with a new revert commit if needed.

## Skill contract

Each approved skill exposes:

`run(payload: dict) -> dict`

Inputs and outputs must be JSON-compatible. The registry must load only explicitly approved skills; it must not dynamically import arbitrary candidate code.

## Implementation order

1. Establish public core contracts, registry, dispatcher and CI.
2. Create and secure the private evaluator repository.
3. Implement evaluator controls and negative tests without an AI model.
4. Add a clearly labelled fake provider and test the end-to-end control flow.
5. Integrate Nemotron using server-side secrets only.
6. Only then attempt a full candidate-generation/evaluation cycle.

## Acceptance criteria

Demo 001 is complete only when a controlled task can move through:
- Missing capability recorded.
- Candidate skill generated.
- Candidate evaluated by the independent private evaluator.
- Failed candidate rejected, or passing candidate presented for human approval.
- Approved skill registered and callable after restart.
- Evidence and version history recorded.

No step may be described as implemented until code and test results verify it.
