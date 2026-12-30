# ULTRON V2 — Safety and Evolution Policy

## Human control
- No self-merge, self-deploy, or self-modification of protected policy.
- Every candidate patch requires explicit user approval.
- The user can disable evolution and revoke tool permissions.

## Code execution
- Never execute generated code in the production server.
- Do not expose an unrestricted shell to the model.
- Do not give candidate code access to credentials, private accounts, or unrelated files.
- Candidate execution remains disabled until isolation is independently reviewed and tested.
- Failed tests or incomplete evidence block promotion.

## Protected areas
Generated candidates may not modify:
- approval requirements;
- authentication and authorization;
- secret handling;
- sandbox boundaries;
- audit logging and rollback controls;
- safety policy.

## Privacy and secrets
- Keep credentials server-side and out of Git.
- Never request that secrets be pasted into chat.
- Minimize logs and redact common secret patterns.
- Memory must be inspectable and controllable by the user.

## Honest status
Use these labels: planned, implemented-unverified, implemented-tested, blocked, or simulated. Never represent a mock as a real integration or a configured provider as connected.
