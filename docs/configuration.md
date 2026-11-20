# Configuration

## Configuration source

Default configuration is defined in `tradingagents/default_config.py`.

The project comments note that `DEFAULT_CONFIG` already applies `TRADINGAGENTS_*` environment variable overrides for settings such as provider, models, and backend URL.

## Major configuration areas

### LLM settings

Examples present in default config:

- `llm_provider`
- `deep_think_llm`
- `quick_think_llm`
- `backend_url`
- `google_thinking_level`
- `openai_reasoning_effort`
- `anthropic_effort`
- `temperature`
- `llm_max_retries`

### Execution controls

- `checkpoint_enabled`
- `output_language`
- `max_debate_rounds`
- `max_risk_discuss_rounds`
- `max_recur_limit`

### Data collection controls

- `news_article_limit`
- `global_news_article_limit`
- `global_news_lookback_days`
- `global_news_queries`

### Vendor routing

`data_vendors` config allows selecting vendors by category such as:

- `core_stock_apis`
- `technical_indicators`
- `fundamental_data`
- `news_data`
- `macro_data`
- `prediction_markets`

`tool_vendors` can override vendor choice at tool granularity.

### Benchmark mapping

The config includes:

- `benchmark_ticker`
- `benchmark_map`

This supports region-aware benchmark comparisons based on ticker suffixes.

## Configuration guidance

- Use quick/cheap models for exploratory runs and heavier models for deeper synthesis.
- Keep debate round counts low initially to control latency and token cost.
- Set retry budgets carefully for provider throttling.
- Prefer explicit vendor chains where deterministic routing matters.
- Enable checkpointing for longer workflows that would be painful to restart.
