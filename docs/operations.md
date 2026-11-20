# Operations

## Runtime characteristics

TradingAgents depends on several external systems:

- LLM APIs
- market/news/macro data APIs
- optional local model endpoints such as Ollama or OpenAI-compatible services

Operational reliability therefore depends on both local configuration and third-party service health.

## Common operational concerns

### 1. Missing or invalid credentials

The repository contains utilities and tests around API-key environment detection and provider validation. If a provider fails at startup, first verify:

- the correct provider is selected,
- the required API key env var is set,
- any custom backend/base URL is valid.

### 2. Model/provider incompatibility

The codebase includes capability and validator modules. If a selected model/provider combination fails, check:

- whether the provider supports the requested reasoning features,
- whether the backend implements the expected OpenAI-compatible surface,
- whether the configured model name matches the target provider.

### 3. Data quality and vendor gaps

The presence of vendor-routing and validation tests suggests the project explicitly defends against bad or stale data. If outputs look weak, inspect:

- vendor configuration,
- ticker normalization,
- stale OHLCV handling,
- missing news/fundamentals coverage.

### 4. Long-running or interrupted jobs

Enable checkpointing for resilience where supported. For repeated research workflows, use decision/memory logging features to preserve context and post-run reflection.

## Safe operation guidance

- Treat generated decisions as analysis artifacts, not unattended execution authority.
- Track model/API cost when using large reasoning models.
- Keep test coverage green when modifying provider, symbol, or dataflow logic.
- Prefer small validation runs before expensive full analyses.
