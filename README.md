# ULTRON — Rebuild V2

ULTRON is a personal assistant project with a mobile-first PWA, a replaceable model layer, local user-controlled data, and a supervised evolution workflow.

> This branch is the V2 foundation. The earlier prototype remains preserved on `main`.

## Current working features

- Responsive Spanish-language PWA shell.
- Basic offline conversation flow that explicitly does **not** pretend to be an AI model.
- Local conversation history with export and deletion controls.
- Local improvement-proposal register with export; proposals remain pending and cannot execute code.
- Provider contract and explicit unavailable-provider state.
- Service-worker app-shell caching.
- Automated syntax checks and Node.js unit tests through GitHub Actions.

## Important limitations

- **No real AI model is connected.** The current assistant replies are deterministic placeholders, not reasoning by an LLM.
- No backend or hosted inference is configured. A model provider cannot be safely added until a genuinely free, eligible, privacy-reviewed hosting route is available.
- Ollama is not a native iPhone server. It remains a possible adapter for a separate compatible host only.
- The proposal register is not autonomous self-programming: it records proposals supplied by the user. It does not generate patches, run code, merge, or deploy.
- GitHub Pages deployment requires Pages to be enabled for the repository. The workflow attempts to enable it where repository permissions allow; a successful deployment must be verified before a public app URL is claimed.

## Non-negotiable constraints

- User budget: **€0**. No subscriptions, paid APIs, trials that can later charge, or hidden usage fees.
- Primary and development device: iPhone using Safari and GitHub's mobile interface.
- Do not require a Windows, macOS, or Linux computer for the initial development workflow.
- Never put provider credentials in browser JavaScript or Git.
- Self-programming is supervised: propose → isolate → validate → explain → ask approval → integrate.
- Never silently alter safety rules, credentials, permissions, or approval gates.
- Never execute generated code in the production process.
- Report only features that have actually been implemented and tested.

## Development

- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Safety and evolution policy](docs/SAFETY.md)
- [Current status and verification](docs/STATUS.md)
- [Independent AI audit prompt](docs/AUDIT_PROMPT.md)

Run checks with Node.js 20 or newer:

```sh
npm run check
npm test
```
