# Architecture decisions

## D-001 — Hybrid Independent identity

ULTRON's project identity is Hybrid Independent. This describes the intended modular architecture, not a claim that the system is already autonomous or independent of hosted services.

## D-002 — NVIDIA Nemotron as target model family

Nemotron is the preferred initial model family. Implement a provider abstraction so the application can use supported NVIDIA-hosted inference endpoints and later local inference. Credentials remain server-side. Hosted quotas and pricing must be checked at setup time.

## D-003 — GitHub as collaboration and change-control layer

GitHub stores source code, decisions, issues, branches, pull requests, and CI results. Feature changes should be proposed through branches and reviewed pull requests.

## D-004 — Supervised self-programming

ULTRON's core differentiator is a measurable evolution pipeline. It may diagnose and prepare candidate improvements, but code execution must occur outside production in a verified isolated runner. Human approval is required before integration.

## D-005 — Mobile-first web interface

The primary user-facing interface should be responsive and usable from an iPhone browser. A native iOS app is not a prerequisite for the first working version.

## D-006 — Honest capability reporting

Every feature must have a clear status: implemented and tested, implemented but unverified, planned, blocked, or simulated. Never describe a mock, design, or test stub as a working integration.
