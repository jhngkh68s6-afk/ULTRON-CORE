# Project status

**Status date:** 2026-12-27  
**Repository:** public  
**Default branch:** main  
**Active implementation branch:** `demo-001/bootstrap`  
**Pull request:** #1 (draft; not merged)

## Implemented on the draft branch

- Python project configuration (Python 3.11+).
- Stable skill contract.
- Explicit registry for approved skills; no dynamic candidate imports.
- Minimal dispatcher that reports missing capabilities.
- Deterministic Spanish duration-parser baseline skill.
- Public tests for the example skill and dispatcher.
- GitHub Actions workflow configured to run public pytest tests on pushes to main and pull requests.

## Not yet verified

- CI execution result for PR #1. The workflow run was not visible when this status was written.
- NVIDIA Nemotron provider connection.
- Persistent memory.
- Automated gap detection and candidate generation.
- Private evaluator repository and hidden-test workflow.
- Isolated execution of generated candidate code.
- End-to-end autonomous evolution cycle.
- Claude repository access.

## Important boundaries

The example duration parser is hand-written baseline code. It does not demonstrate that ULTRON generated, evaluated, or improved a skill autonomously.

No generated code is executed. No NVIDIA keys or other secrets are stored in this repository.

## Next milestones

1. Review and pass CI for PR #1; owner reviews before merging.
2. Create a separate private repository named `ULTRON-EVAL`.
3. Implement evaluator attempt accounting, candidate validation and negative tests in that private repository.
4. Add a fake provider and a testable gap → proposal → candidate workflow.
5. Integrate Nemotron through server-side secrets after the control flow is tested.
6. Enable candidate execution only after the private runner is independently reviewed.

## Reporting rule

Record exact test commands and outcomes. Distinguish implemented, simulated, configured and unavailable features. Never infer success from configuration alone.
