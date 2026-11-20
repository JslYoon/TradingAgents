# Usage

## Python library usage

The most direct programmatic interface is `TradingAgentsGraph`.

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG

config = DEFAULT_CONFIG.copy()
config["llm_provider"] = "openai"
config["deep_think_llm"] = "gpt-5.5"
config["quick_think_llm"] = "gpt-5.4-mini"
config["max_debate_rounds"] = 2

ta = TradingAgentsGraph(debug=True, config=config)
_, decision = ta.propagate("NVDA", "2026-01-15")
print(decision)
```

## CLI workflow

The CLI, implemented with Typer and Rich, supports an interactive workflow that includes:

- selecting or confirming a provider,
- choosing models,
- choosing analysts and research depth,
- entering ticker/symbol information,
- tracking progress as analysts run,
- viewing final report sections and decision output.

## Asset and symbol support

From the README and tests, the project supports a variety of symbol formats including:

- US tickers, e.g. `NVDA`
- exchange-qualified international tickers, e.g. `7203.T`, `AZN.L`, `RELIANCE.NS`
- crypto pairs, e.g. `BTC-USD`, `ETH-USD`

The presence of tests around symbol normalization, identity, ticker handling, and safe ticker components indicates symbol parsing is a material part of the codebase.

## Reports and outputs

The system appears to generate staged reports such as:

- market report
- sentiment report
- news report
- fundamentals report
- investment plan
- trader investment plan
- final trade decision

These sections are reflected directly in CLI code via report section mappings.

## Persistence and recovery

The repository README and config indicate support for:

- checkpoint/resume,
- decision logging,
- memory logging / reflection features.

These are useful for long-running analyses or experimentation workflows where a failed run should resume rather than restart from scratch.
