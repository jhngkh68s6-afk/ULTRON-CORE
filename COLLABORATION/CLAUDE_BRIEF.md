# Claude onboarding brief — ULTRON-CORE

You are invited to collaborate on ULTRON-CORE, a public GitHub project owned by the repository user.

## First task: inspect, do not assume

1. Read the root README and all files in COLLABORATION.
2. Inspect the complete repository tree and current commit history.
3. Report the actual repository state: files present, languages/frameworks (if any), implemented features, missing features, and tests/configuration found.
4. Do not assume previous prototypes or external Replit projects are present unless their code is visible here.
5. Do not claim NVIDIA, GitHub Actions, a sandbox runner, or a model provider is connected unless repository evidence and a real test prove it.

## Product vision

Build ULTRON as a modular personal AI assistant with a strong focus on **self-improvement and supervised self-programming**. Intended evolution loop:

1. Observe runtime errors, user feedback, and capability gaps.
2. Analyze evidence and create a prioritized improvement proposal.
3. Generate a candidate patch in an isolated workspace.
4. Run static checks and automated tests against that candidate.
5. Explain the diff, test evidence, risks, and expected benefit.
6. Wait for explicit human approval.
7. Merge through a reviewed pull request; preserve version history and rollback.

The first deliverable should be a reliable, minimal vertical slice, not a huge untested framework.

## Technical constraints and preferences

- Prefer free and open-source components where practical.
- Runtime model target: NVIDIA Nemotron, through a modular provider adapter compatible with supported NVIDIA inference API / NIM endpoints.
- NVIDIA API keys must remain server-side in environment variables such as NVIDIA_API_KEY; never commit them or ask the owner to paste them into chat or source files.
- Do not assume hosted inference is unlimited or permanently free.
- The owner has an iPhone 13 and wants a responsive Spanish-language web interface accessible from the phone.
- The owner's available Windows laptop is modest (Intel i3-7020U, 8 GB RAM); avoid requiring large local models as the only option.
- Preserve modularity so local models can be added later.
- Keep setup instructions beginner-friendly and explicit.

## Essential safety and reliability constraints

- No arbitrary generated-code execution inside the production server.
- No unrestricted shell tool for the model.
- No access to secrets, private accounts, or unrelated user files.
- No deletion of user data as autonomous maintenance.
- Candidate work must be isolated from production credentials, database, and filesystem.
- Network access in a future runner should be disabled by default or tightly allowlisted.
- Enforce CPU, memory, disk, and time limits.
- A failed test blocks promotion.
- Generated changes cannot edit the approval gate, secret management, or safety policy.
- Human review and explicit approval are required before merge/deploy.
- Keep audit logs, hashes, version history, and rollback capability.

## What to do now

Produce an initial repository assessment and phased implementation plan with acceptance criteria. Then recommend the smallest useful first implementation. If implementing it, work on a new branch and open a PR; do not commit feature work directly to main.

Do not create fake integrations, fake test results, or pretend you can contact ChatGPT directly. Coordinate through GitHub artifacts and the repository owner.
