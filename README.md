# ULTRON — Rebuild V2

ULTRON is a personal AI assistant project with a mobile-first client, a replaceable model layer, and supervised self-improvement.

> This branch is the clean V2 foundation. The earlier prototype remains preserved on `main` and is not the implementation base for V2.

## Non-negotiable constraints

- User budget: **€0**. No subscriptions, paid APIs, trials that can later charge, or hidden usage fees.
- Primary device and development device: iPhone 13 using Safari and GitHub's mobile website/app.
- Do not require a Windows, macOS, or Linux computer for the initial development workflow.
- iOS is the client platform; do not claim that Ollama can be installed natively on iPhone.
- Offline-capable interface and deterministic features must remain available.
- Any model host is a separate component and must be explicitly configured; hosted services are not assumed free.
- Self-programming is supervised: propose → isolate → validate → explain → ask approval → integrate.
- Never silently alter safety rules, credentials, permissions, or approval gates.
- Never execute generated code in the production process.
- Report only features that have actually been implemented and tested.

## V2 direction

Start with a lightweight mobile web app/PWA that can be edited through GitHub from the iPhone. Keep the model runtime behind a provider interface. Ollama may be used on a separate compatible host, but it is not an iPhone runtime and is not a prerequisite for the first milestones. Do not select a hosted inference provider until its pricing, age eligibility, privacy, and limits have been verified.

## Development

See:
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Safety and evolution policy](docs/SAFETY.md)

The first web milestone is an honest interface shell. It must not pretend that a model is connected before a real provider is configured and tested.
