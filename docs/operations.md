# Operational notes

## Configuration and secrets

TradingAgents depends on external providers for both model execution and market data.

Operationally important inputs include:

- LLM API keys for the chosen provider
- optional data-provider credentials such as `ALPHA_VANTAGE_API_KEY` or `FRED_API_KEY`
- optional endpoint overrides such as `TRADINGAGENTS_LLM_BACKEND_URL` or `OLLAMA_BASE_URL`

The repository includes `.env.example` and `.env.enterprise.example` templates, but the runtime also accepts direct environment variables.

## Persistence locations

Defaults from `tradingagents/default_config.py`:

- `results_dir`: `~/.tradingagents/logs`
- `data_cache_dir`: `~/.tradingagents/cache`
- `memory_log_path`: `~/.tradingagents/memory/trading_memory.md`

These can be overridden with:

- `TRADINGAGENTS_RESULTS_DIR`
- `TRADINGAGENTS_CACHE_DIR`
- `TRADINGAGENTS_MEMORY_LOG_PATH`

## Checkpointing and recovery

When `checkpoint_enabled` is set, the graph recompiles with a SQLite-backed LangGraph checkpointer.

Operational implications:

- successful runs clear their checkpoint state
- interrupted runs can resume on the next invocation with the same logical run signature
- changing analyst selection, debate depth, risk depth, or asset type invalidates the old checkpoint intentionally

## Output artifacts

A successful run may create:

- a JSON full-state log per trade date
- a multi-folder Markdown report tree
- memory-log entries for later reflection
- cached market/provider data under the cache directory

## External dependencies and caveats

- The framework relies on upstream API availability and quota behavior.
- LLM-backed outputs are non-deterministic even when temperature is reduced.
- Reflection on a prior decision can be deferred when fresh price data is not yet available.
- Some provider integrations are optional extras and may require additional packages.

## Logging and observability

The repository clearly persists reports and JSON state to disk. It does not show an in-repo metrics backend or centralized logging integration.

TODO: If a deployment wraps this project with application logging, traces, or dashboards, document that operating model here.

## Security considerations

- Do not commit `.env` files or provider secrets.
- Treat model and market-provider credentials as runtime-only configuration.
- Review report output paths before running shared or multi-user environments because generated reports contain trading analysis and final decisions.

## Catalog registration note

This repository can be cataloged in Backstage or RHDH using `catalog-info.yaml` in the repository root. Depending on platform configuration, an additional catalog registration or discovery rule may still be required before the component appears in the software catalog.
