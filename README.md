# ULTRON — Rebuild V2

ULTRON is a personal AI assistant project with a local-first, hybrid architecture and a supervised self-improvement system.

> This branch is the clean V2 foundation. The earlier prototype remains preserved on `main` as Experiment 001 and is not the implementation base for V2.

## Non-negotiable constraints

- Total user budget: **€0**. No subscriptions, paid APIs, trials that can later charge, or hidden usage fees.
- Must have an offline-capable mode; online services are optional and must be explicitly confirmed as free before use.
- Primary client: responsive Spanish-language web app/PWA usable from an iPhone 13.
- Development host: Windows laptop, Intel Core i3-7020U, 8 GB RAM. Avoid requiring large local models.
- Self-programming is supervised: propose → isolate → validate → explain → ask approval → integrate.
- Never silently alter safety rules, credentials, permissions, or approval gates.
- Never execute generated code in the production process.
- Report only features that have actually been implemented and tested.

## V2 direction

Start with a small, reliable Python core and provider interface. Keep the model runtime replaceable. Prefer local inference (for example, a small Ollama-compatible model if the laptop can handle it); do not make a local large model a hard requirement. Any hosted inference provider is optional, quota-limited unless proven otherwise, and disabled by default.

## Development

See:
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Safety and evolution policy](docs/SAFETY.md)

No implementation is claimed by these documents alone.
