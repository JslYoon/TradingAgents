# Architecture

## High-level structure

TradingAgents is organized as a LangGraph-driven workflow that coordinates specialized agents and data tools around one analysis request.

Core layers:

- **Entrypoints**: `main.py` for a simple scripted example and `cli/main.py` for the interactive terminal workflow.
- **Orchestration**: `TradingAgentsGraph` in `tradingagents/graph/trading_graph.py` wires LLM clients, tool nodes, memory, checkpoints, and report generation.
- **Agent roles**: analyst, researcher, trader, risk, and portfolio manager implementations live under `tradingagents/agents/`.
- **Data access**: `tradingagents/dataflows/` provides market, fundamentals, news, macro, and prediction-market data adapters.
- **LLM abstraction**: `tradingagents/llm_clients/` maps provider names to concrete client implementations.

## Request lifecycle

A run of `TradingAgentsGraph.propagate()` performs these major steps:

1. Resolve pending memory-log entries for the same ticker and generate reflections when price data is available.
2. Build provider-specific deep-thinking and quick-thinking LLM clients from configuration.
3. Resolve deterministic instrument identity and inject that context into the graph state.
4. Create LangGraph tool nodes for four tool domains:
   - `market`
   - `social`
   - `news`
   - `fundamentals`
5. Execute the compiled graph through the selected analyst set and downstream decision stages.
6. Save the final state to disk and store the final trade decision for future reflection.
7. Optionally clear checkpoint state after a successful run.

## Agent pipeline

The repository models a staged decision process:

### 1. Analyst team

The analyst stage gathers and synthesizes source data:

- **Market Analyst**: price action and indicators
- **Sentiment Analyst**: sentiment/news style inputs
- **News Analyst**: broader company and macro news context
- **Fundamentals Analyst**: company fundamentals and statements

### 2. Research team

Bull and bear researchers debate the evidence, and the research manager produces an investment plan.

### 3. Trader

The trader converts the research output into a proposed trading plan.

### 4. Risk management

Aggressive, neutral, and conservative risk perspectives debate the plan before the portfolio manager issues the final decision.

## External dependencies

### LLM providers

`tradingagents/llm_clients/factory.py` routes requests to provider-specific clients. The codebase explicitly supports:

- OpenAI-compatible providers
- Anthropic
- Google
- Azure OpenAI
- AWS Bedrock

### Market and content providers

`tradingagents/default_config.py` defines category-level vendor selection for:

- core stock APIs
- technical indicators
- fundamental data
- news data
- macro data
- prediction markets

Default vendors include `yfinance`, `fred`, and `polymarket`, with `alpha_vantage` available in several categories.

## Persistence and outputs

The framework writes several classes of runtime artifacts:

- **JSON run logs** under `results_dir/<ticker>/TradingAgentsStrategy_logs/`
- **Markdown report trees** via `write_report_tree()`
- **SQLite checkpoints** under `data_cache_dir/checkpoints/` when checkpointing is enabled
- **Memory log entries** through `TradingMemoryLog`

## Error handling and resumability

Two architectural choices stand out in the code:

- **Checkpoint-aware execution**: `checkpoint_enabled` recompiles the graph with a per-ticker SQLite checkpointer so interrupted runs can resume.
- **Graph-shape invalidation**: the checkpoint thread ID includes selected analysts, debate depth, risk depth, and asset type to avoid resuming against an incompatible graph shape.

## TODOs

- TODO: Document any deployment-specific wrapper around the CLI if this repository is embedded in a larger service.
- TODO: If the maintainers expose metrics or tracing outside this repository, add that integration path here.
