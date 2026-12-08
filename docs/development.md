# Development

## Prerequisites

- Python 3.10+
- A virtual environment tool of your choice
- At least one supported LLM provider credential
- Optional data-provider credentials depending on the selected vendor chain

The repository README documents common environment variables such as:

- `OPENAI_API_KEY`
- `GOOGLE_API_KEY`
- `ANTHROPIC_API_KEY`
- `ALPHA_VANTAGE_API_KEY`
- provider-specific alternatives for Azure, Bedrock, Ollama, OpenRouter, Qwen, GLM, and MiniMax

## Local setup

### Standard install

```bash
git clone https://github.com/JslYoon/TradingAgents.git
cd TradingAgents
python3 -m venv .venv
. .venv/bin/activate
pip install .
```

### Development install

```bash
pip install ".[dev]"
```

### Optional Bedrock support

```bash
pip install ".[bedrock]"
```

## Running the project

### Interactive CLI

```bash
tradingagents
# or
python -m cli.main
```

### Programmatic example

```bash
python main.py
```

`main.py` builds a `TradingAgentsGraph` from `DEFAULT_CONFIG` and runs `propagate("NVDA", "2024-05-10")`.

### Docker

```bash
cp .env.example .env
docker compose run --rm tradingagents
```

For Ollama-backed local models:

```bash
docker compose --profile ollama run --rm tradingagents-ollama
```

## Tests and linting

`pyproject.toml` configures Pytest and Ruff.

Common commands:

```bash
pytest
ruff check .
```

If you need a quicker feedback loop, target a subset:

```bash
pytest tests/test_checkpoint_resume.py
pytest tests/test_provider_registry.py
```

## Configuration model

The runtime uses `DEFAULT_CONFIG` from `tradingagents/default_config.py` and then overlays `TRADINGAGENTS_*` environment variables.

Examples:

- `TRADINGAGENTS_LLM_PROVIDER`
- `TRADINGAGENTS_DEEP_THINK_LLM`
- `TRADINGAGENTS_QUICK_THINK_LLM`
- `TRADINGAGENTS_LLM_BACKEND_URL`
- `TRADINGAGENTS_OUTPUT_LANGUAGE`
- `TRADINGAGENTS_CHECKPOINT_ENABLED`
- `TRADINGAGENTS_TEMPERATURE`
- `TRADINGAGENTS_LLM_MAX_RETRIES`

The code intentionally fails fast on invalid boolean or numeric overrides rather than silently falling back to defaults.

## Expected local outputs

By default, TradingAgents writes state under `~/.tradingagents/`:

- `logs/` for result artifacts
- `cache/` for cached data and checkpoints
- `memory/` for the trading memory log

## Contributor guidance

When changing behavior, keep an eye on:

- cross-provider compatibility in `llm_clients/`
- ticker/path safety helpers in `dataflows/utils.py`
- checkpoint compatibility when changing graph shape
- CLI and programmatic behavior parity for report generation
