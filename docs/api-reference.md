# API reference

## CLI entrypoint

The package exposes a console script named `tradingagents`:

```toml
[project.scripts]
tradingagents = "cli.main:app"
```

The CLI is built with Typer and drives an interactive analysis session.

Typical usage:

```bash
tradingagents
```

Alternative source-based invocation:

```bash
python -m cli.main
```

## Python API

## `TradingAgentsGraph`

Defined in `tradingagents/graph/trading_graph.py`.

### Constructor

```python
TradingAgentsGraph(
    selected_analysts=("market", "social", "news", "fundamentals"),
    debug=False,
    config=None,
    callbacks=None,
)
```

Parameters:

- `selected_analysts`: iterable of enabled analyst domains
- `debug`: when true, streams graph chunks and prints message updates
- `config`: runtime configuration dictionary; defaults to `DEFAULT_CONFIG`
- `callbacks`: optional callback handlers passed through to LLM clients

### `propagate(company_name, trade_date, asset_type="stock")`

Runs the full graph for one ticker/date pair.

Behavior visible in code:

- resolves pending reflections for the same ticker before the new run
- resolves deterministic instrument identity
- optionally resumes from a checkpoint when enabled
- stores final state to disk and returns both raw final state and processed decision text

Example:

```python
from tradingagents.default_config import DEFAULT_CONFIG
from tradingagents.graph.trading_graph import TradingAgentsGraph

config = DEFAULT_CONFIG.copy()
graph = TradingAgentsGraph(debug=True, config=config)
final_state, decision = graph.propagate("NVDA", "2026-01-15")
print(decision)
```

### `save_reports(final_state, ticker, save_path=None)`

Writes the Markdown report tree for a completed run and returns the generated report path.

If `save_path` is omitted, the method creates a timestamped directory beneath:

```text
<results_dir>/reports/<safe_ticker>_<timestamp>/
```

### `resolve_instrument_context(ticker, asset_type="stock")`

Resolves ticker identity and returns a context string used to anchor agents to the intended instrument.

## Configuration API

## `DEFAULT_CONFIG`

Defined in `tradingagents/default_config.py`.

Notable groups of settings:

- LLM provider/model selection
- provider-specific thinking/reasoning knobs
- temperature and retry policy
- checkpointing
- output language
- debate/risk depth
- news fetch breadth
- vendor selection
- benchmark ticker mapping

## Report output contract

`tradingagents/reporting.py` writes sectioned Markdown outputs for:

1. analysts
2. research
3. trading
4. risk
5. portfolio decision

It also writes a consolidated `complete_report.md`.

## Checkpoint contract

When `checkpoint_enabled` is true, `tradingagents/graph/checkpointer.py` stores per-ticker SQLite checkpoints and keys resume state by:

- ticker
- trade date
- selected analysts
- debate depth
- risk depth
- asset type

That prevents incompatible graph configurations from reusing stale checkpoints.
