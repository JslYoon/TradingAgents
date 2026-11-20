# Testing

## Test framework

The repository uses `pytest`.

From `pyproject.toml`:

- test path: `tests`
- markers: `unit`, `integration`, `smoke`
- strict marker handling enabled

## Run tests

```bash
pytest
```

Targeted examples:

```bash
pytest tests/test_reporting.py
pytest -m unit
pytest -m smoke
```

## What the tests cover

The test names indicate broad coverage across:

- reporting
- date boundaries
- provider registry and capability routing
- symbol normalization and ticker handling
- market data validation
- checkpoint/resume
- memory logging
- structured agent prompts and execution
- vendor errors and fallback behavior
- API-key environment mapping
- CLI config precedence and no-console behavior
- internationalization coverage

This is a strong signal that the repo values edge-case behavior and provider abstraction correctness.
