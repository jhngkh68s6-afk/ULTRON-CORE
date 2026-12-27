# Capability gap detection and Nemotron adapter

## What this slice implements
- Uses the public core's existing capability-gap detector, which consumes the dispatcher's `skill` field and preserves only allowlisted request evidence.
- Sends a narrowly scoped generation request to NVIDIA's OpenAI-compatible chat-completions endpoint.
- Returns candidate source text to the caller; it does not write files, execute code, evaluate candidates, create commits, or merge changes.
- Reads `NVIDIA_API_KEY`, `NVIDIA_MODEL`, and `NVIDIA_BASE_URL` from server-side environment configuration. The default endpoint is `https://integrate.api.nvidia.com/v1`.

## Roman numeral task boundary
The generation prompt names only `skills/roman_to_int/skill.py` and includes the requested 1..3999 canonical uppercase contract. This repository change does **not** contain that skill implementation. Nemotron must generate it in the later isolated candidate workflow.

## Request and response limits
- Accepts only a strictly validated `CapabilityGap` for `roman_to_int`. The prompt receives constant data only; the original request and evidence are never sent.
- Sends the key only to `https://integrate.api.nvidia.com/v1`; redirects are never followed.
- Rejects responses over 1,000,000 bytes and `finish_reason="length"`.
- `total_timeout` (60 s) bounds how long the caller waits. It does not kill the socket: a slow server may leave a daemon thread behind (at most 4 pending).

## Configuration
- Required: `NVIDIA_API_KEY`
- Optional: `NVIDIA_MODEL` (default `nvidia/nemotron-3-nano-30b-a3b`)
- `NVIDIA_BASE_URL`, if set, must equal the official endpoint.

Never commit credentials. No live NVIDIA call was made as part of this change.

## Limits / next integration
The adapter currently returns untrusted text. A future orchestrator must write it only to the exact candidate path in a disposable isolated workspace, enforce the one-folder diff, run the private evaluator at most three times, and reject on any failed evaluation. No generated code may run in the application process.
