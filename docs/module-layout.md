# Module layout

## Top-level repository layout

### `tradingagents/`

Primary Python package containing the reusable framework.

- `agents/`: role implementations, shared schemas, and tool helpers
- `dataflows/`: data vendor adapters and market-data validation
- `graph/`: orchestration, checkpointing, propagation, setup, and signal processing
- `llm_clients/`: provider abstraction and client factories
- `default_config.py`: runtime defaults and environment-variable overrides
- `reporting.py`: Markdown report persistence helpers

### `cli/`

Interactive terminal interface built with Typer and Rich.

Key responsibilities:

- prompt the user for ticker, provider, model, and analyst choices
- validate/provider-select API key requirements
- stream progress and partial report updates
- write the same report tree used by headless runs

### `tests/`

Pytest-based regression coverage. The test names indicate strong coverage around:

- provider/model selection
- environment-variable overrides
- symbol handling and market identity
- checkpoint resume behavior
- data-vendor hardening and fallback logic
- structured agent prompts and execution flow

### `scripts/`

Utility scripts for ad hoc smoke testing.

### Root files

- `README.md`: user-facing overview and setup instructions
- `pyproject.toml`: package metadata, dependencies, CLI entrypoint, pytest, and Ruff config
- `requirements.txt`: dependency convenience file
- `docker-compose.yml` and `Dockerfile`: container-based execution options
- `.env.example` and `.env.enterprise.example`: configuration templates

## Package-level responsibilities

### `tradingagents/agents/`

Implements the domain roles that participate in the workflow.

Representative subpackages:

- `analysts/`
- `researchers/`
- `managers/`
- `risk_mgmt/`
- `trader/`
- `utils/`

### `tradingagents/dataflows/`

Encapsulates external market and content sources.

Examples visible in the repository:

- Alpha Vantage adapters
- FRED adapter
- Polymarket adapter
- Reddit and StockTwits integrations
- Yahoo Finance data access and news helpers
- symbol normalization and data validation utilities

### `tradingagents/graph/`

Holds the orchestration machinery.

Important modules:

- `trading_graph.py`: main facade used by CLI and programmatic callers
- `setup.py`: graph construction
- `propagation.py`: graph execution input/state helpers
- `conditional_logic.py`: debate/risk routing behavior
- `checkpointer.py`: resumable SQLite-backed checkpoints
- `signal_processing.py`: converts verbose decisions into the extracted signal

### `tradingagents/llm_clients/`

Converts provider strings plus model names into provider-specific client objects. The factory imports heavy SDKs lazily so test collection and local imports do not require every provider dependency up front.

## Practical navigation tips

If you are changing...

- **CLI behavior**: start in `cli/main.py` and `cli/utils.py`
- **default runtime config**: start in `tradingagents/default_config.py`
- **workflow stages or orchestration**: start in `tradingagents/graph/`
- **agent prompts/tool usage**: start in `tradingagents/agents/`
- **market/news vendor integrations**: start in `tradingagents/dataflows/`
- **provider/model routing**: start in `tradingagents/llm_clients/`
