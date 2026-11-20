# Repository Layout

## Top-level files and directories

- `README.md`: project overview and usage examples
- `CHANGELOG.md`: release history
- `pyproject.toml`: packaging, dependencies, pytest, and ruff config
- `Dockerfile`: container build recipe
- `docker-compose.yml`: local multi-container orchestration entry
- `main.py`: minimal direct usage example
- `tests/`: automated tests
- `cli/`: CLI implementation
- `tradingagents/`: package source
- `assets/`: images and README/CLI illustrations
- `scripts/`: helper scripts

## Package layout

### `tradingagents/`

Key subareas include:

- `graph/`: orchestration and execution graph logic
- `dataflows/`: market, macro, and alternative data integrations
- `llm_clients/`: provider adapters and validation
- `reporting.py`: report generation/output helpers
- `default_config.py`: default runtime config

### `cli/`

Contains the user-facing terminal application, prompt helpers, rendering logic, and related support code.

### `tests/`

Contains a substantial automated regression suite covering provider behavior, data flows, CLI handling, symbols, configuration, and reporting.
