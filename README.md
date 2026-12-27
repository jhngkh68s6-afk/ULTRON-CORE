# ULTRON-CORE

**Hybrid Independent AI assistant with an autonomous evolution engine.**

ULTRON is a long-term personal AI assistant project. Its central engineering goal is a measurable, testable self-improvement and self-programming workflow: inspect capabilities, identify gaps, propose code changes, generate candidates, run tests, report results, and request human approval before integration.

## Current status

This repository is newly initialized. The documents in COLLABORATION define the project direction. The application, NVIDIA integration, and real code-generation runner are **not implemented merely by creating these documents**. All implementation claims must be backed by code and test results.

## Core priorities

1. Build a working assistant core with a modular model-provider interface.
2. Integrate NVIDIA Nemotron through server-side configuration.
3. Build a transparent evolution loop: observe → diagnose → propose → implement candidate → test → review → approve → integrate.
4. Keep persistent, inspectable memory and evolution history.
5. Make the interface usable from an iPhone browser.
6. Prefer free/open components; never promise unlimited free hosted inference.

## Non-negotiable engineering rules

- Never commit API keys, tokens, passwords, personal data, or .env files.
- Keep secrets in environment variables / GitHub Secrets.
- Never execute generated code directly in production.
- Generated changes cannot silently modify safeguards, permissions, secret handling, or approval requirements.
- Keep candidate changes isolated, versioned, reviewable, and reversible.
- A failed test blocks promotion.
- Human approval is required before merge or deployment.
- Document what is implemented, simulated, and unavailable.

## Start here

- COLLABORATION/STATUS.md — verified project status
- COLLABORATION/README.md — working agreement
- COLLABORATION/CLAUDE_BRIEF.md — Claude onboarding and first task
- COLLABORATION/DECISIONS.md — architecture decisions

## Collaboration

ChatGPT coordinates architecture and integration in this conversation. Claude can inspect this repository, propose or implement changes on a branch, and open pull requests. They do not communicate directly; GitHub issues, branches, commits, and pull requests are the shared record. The repository owner reviews and approves changes.
