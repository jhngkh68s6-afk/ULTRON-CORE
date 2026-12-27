# Collaboration workflow

## Roles

- **Project owner:** sets priorities, provides credentials only through secure provider settings, and approves merges/deployments.
- **ChatGPT:** architecture, task decomposition, integration planning, test strategy, and review in the ChatGPT conversation.
- **Claude:** repository inspection, implementation proposals, code changes on its own branch, tests, and pull requests.
- **NVIDIA Nemotron:** intended model provider used by ULTRON at runtime. It is not a human collaborator and does not automatically implement repository changes.
- **GitHub:** shared source of truth for code, issues, pull requests, decisions, and CI.

ChatGPT and Claude do not have a direct private communication channel. Coordinate through this repository. The owner may relay tasks and reviews between assistants.

## Workflow

1. Read the root README and all files in COLLABORATION before coding.
2. Inspect existing code and issues before proposing architecture changes.
3. Create a focused branch, e.g. claude/short-task or chatgpt/short-task.
4. Make small, reviewable commits. Do not work directly on main for feature changes.
5. Add or update tests and documentation with each change.
6. Run relevant checks and report exact commands and results. Never claim a test ran if it did not.
7. Open a pull request with purpose, design, files changed, risks, test evidence, and limitations.
8. The project owner reviews and explicitly approves merging.
9. Update STATUS after meaningful changes.

## Pull request checklist

- [ ] Scope is focused and linked to a task.
- [ ] No secrets, tokens, personal data, or local environment files included.
- [ ] Tests cover new behavior and relevant failure paths.
- [ ] Typecheck, lint, build, and tests run where applicable; results reported accurately.
- [ ] No generated code is executed in production.
- [ ] No silent changes to safeguards, permissions, secret handling, or approval rules.
- [ ] Rollback and recovery implications documented.

## Handoff format

Include goal and acceptance criteria; relevant files and current behavior; constraints and prior decisions; commands/tests actually run and output; unresolved questions and next action.

## Security and autonomy boundary

ULTRON may eventually generate candidate code and run it in a dedicated isolated environment. Until a real, independently verified runner exists, code execution and candidate promotion must remain disabled. A simulated runner or mocked test is not evidence of real isolation.
