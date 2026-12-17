# TradingAgents

TradingAgents is a Python framework for running a multi-agent trading workflow over a ticker and trade date. The repository ships both an interactive CLI and a programmatic API built around `TradingAgentsGraph`.

## What this repository contains

The codebase combines five major concerns:

1. **Interactive execution** via the Typer-based CLI in `cli/`.
2. **Graph orchestration** via LangGraph components under `tradingagents/graph/`.
3. **Agent logic and tool wrappers** under `tradingagents/agents/`.
4. **Market and model integrations** under `tradingagents/dataflows/` and `tradingagents/llm_clients/`.
5. **Software-template scaffolding** for TradingAgents-based workspaces under `scaffolder/tradingagents-workspace/`.

## Runtime flow at a glance

A typical run follows this sequence:

1. Load `DEFAULT_CONFIG` and apply any `TRADINGAGENTS_*` environment overrides.
2. Select or infer the ticker, asset type, model provider, and analyst set.
3. Build a `TradingAgentsGraph` with provider-specific LLM clients.
4. Resolve the instrument context and gather external data through tool nodes.
5. Run analyst, research, trading, risk, and portfolio decision stages.
6. Save JSON and Markdown outputs under the configured results directory.
7. Store the final decision for later reflection when return data becomes available.

## Who these docs are for

These TechDocs are written for maintainers and developers working on the repository, not for end users of a hosted product.

Use the sections in this site for:

- **Architecture**: graph structure, data flow, and external dependencies.
- **Module layout**: where the main packages and entrypoints live.
- **Development**: local setup, test commands, and common workflows.
- **API reference**: CLI and Python entrypoints.
- **Operational notes**: configuration, persistence, checkpoints, and caveats.
- **Software template**: how the bundled RHDH/Backstage software template is structured and registered.

## Important repository facts

- The package name is `tradingagents`.
- The CLI entrypoint is exposed as `tradingagents` via `pyproject.toml`.
- Default runtime state is stored under `~/.tradingagents/` unless overridden.
- The framework supports multiple LLM and data providers, selected in configuration rather than hard-coded in business logic.
- The root `catalog-info.yaml` defines both the repository `Component` and the `tradingagents-workspace` software template.

## Related resources

- [Repository](https://github.com/JslYoon/TradingAgents)
- [Technical paper](https://arxiv.org/abs/2412.20138)
- [Main README](https://github.com/JslYoon/TradingAgents/blob/main/README.md)
