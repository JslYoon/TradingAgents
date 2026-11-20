# Installation and Setup

## Prerequisites

- Python 3.10 or newer
- Network access to selected LLM providers and data vendors
- Appropriate API keys for the providers you enable

## Install from source

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

For development dependencies:

```bash
pip install -e .[dev]
```

For Amazon Bedrock support:

```bash
pip install -e .[bedrock]
```

## Environment configuration

The repo includes examples such as:

- `.env.example`
- `.env.enterprise.example`

The codebase also indicates support for environment-driven overrides using `TRADINGAGENTS_*` configuration variables and provider-specific API-key environment variables.

Examples of configuration areas surfaced in the code and tests:

- LLM provider selection
- deep-think and quick-think model names
- backend/base URL overrides
- reasoning/thinking effort options
- API-key selection
- data vendor routing
- checkpoint enablement

## Minimal Python example

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG

config = DEFAULT_CONFIG.copy()
ta = TradingAgentsGraph(debug=True, config=config)
_, decision = ta.propagate("NVDA", "2024-05-10")
print(decision)
```

## CLI usage

Install the package and run:

```bash
tradingagents
```

The CLI walks the user through provider/model and analysis choices, then streams progress and final output in a rich terminal UI.

## Container-oriented files

The repository also includes:

- `Dockerfile`
- `docker-compose.yml`

These suggest the project can be containerized for consistent local or hosted execution, though exact deployment conventions should be validated against the repository’s current README and compose settings.
