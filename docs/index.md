# TradingAgents

TradingAgents is a Python-based multi-agent trading analysis framework that uses LLM-driven analyst roles, a debate/reflection workflow, and market-data integrations to produce trading decisions for a target asset and date.

The repository combines:

- a Python package (`tradingagents`) that implements the orchestration graph,
- a CLI (`tradingagents`) for interactive analysis runs,
- pluggable LLM provider support,
- pluggable market/news/macro data flows,
- persistence features for checkpoint/resume and memory logging,
- a test suite covering provider routing, data handling, symbol normalization, reporting, and CLI behavior.

## Source of truth

This GitHub repository is the source of truth for the service metadata and documentation surfaced in RHDH:

- Catalog definition: `catalog-info.yaml`
- TechDocs configuration: `mkdocs.yml`
- Documentation content: `docs/`

After the catalog entry is registered in RHDH and these files are merged to the default branch, RHDH can build and publish the documentation for the catalog page directly from this repository.

## What the system does

At a high level, TradingAgents:

1. Accepts an instrument symbol and analysis date.
2. Gathers supporting data from configured vendors.
3. Runs specialist analyst roles such as market, news, sentiment, and fundamentals.
4. Produces a research synthesis and trader plan.
5. Runs risk perspectives.
6. Produces a final portfolio decision.
7. Optionally records checkpoints and memory for recovery/reflection.

## Primary entry points

- `main.py`: minimal Python example using `TradingAgentsGraph` directly.
- `cli/main.py`: Typer-based CLI application exposed as the `tradingagents` command.
- `tradingagents/graph/trading_graph.py`: orchestration graph implementation.
- `tradingagents/default_config.py`: central default configuration and env override behavior.

## Supported problem domain

The project is aimed at LLM-assisted trading analysis rather than direct brokerage execution. It supports multiple asset symbol formats, including US equities, international exchange suffixes, and crypto symbols such as `BTC-USD`.

## Notable capabilities

- Multiple LLM providers, including OpenAI, Google, Anthropic, Azure OpenAI, Ollama, OpenRouter, Bedrock, and other OpenAI-compatible endpoints.
- Configurable “deep think” and “quick think” models.
- Configurable analyst selection and debate depth.
- Vendor routing for stock, fundamentals, news, macro, and prediction market data.
- Report generation and persistence helpers.
- Checkpoint/resume support through LangGraph checkpointing.

## Packaging summary

From `pyproject.toml`:

- Package name: `tradingagents`
- Version: `0.3.1`
- Python: `>=3.10`
- CLI script: `tradingagents = cli.main:app`

## Important caveat

This documentation describes the repository’s code, interfaces, and operational behavior. It should not be interpreted as financial advice.
