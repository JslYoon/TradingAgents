# Software template

This repository now includes a Backstage / Red Hat Developer Hub software template named **`tradingagents-workspace`**. The template is declared in the root `catalog-info.yaml` alongside the repository's `Component` entity.

## What the template scaffolds

The template creates a new Python repository for TradingAgents-based research work. Generated repositories include:

- a `pyproject.toml` with a dependency on `tradingagents`
- a runnable sample entrypoint and strategy module
- a `catalog-info.yaml` component descriptor
- starter TechDocs files (`mkdocs.yml` and `docs/index.md`)
- an `.env.example` describing the minimum configuration

## Template inputs

The template asks for:

- repository and service name
- Python package name
- catalog owner reference
- GitHub repository destination
- default ticker and LLM provider
- debate-round and output-language defaults

## Registration behavior

RHDH does not mutate the catalog from this repository automatically. After the pull request that adds the template merges, one of these must happen for the template to appear under **Software Templates**:

1. the repository is already discovered by a GitHub integration that reads `catalog-info.yaml`, or
2. an operator registers `https://github.com/JslYoon/TradingAgents/blob/main/catalog-info.yaml` in the catalog.

Once the location is ingested, both entities from the file should appear:

- `Component:default/tradingagents`
- `Template:default/tradingagents-workspace`

## Generated project behavior

The scaffolded project intentionally stays small. It provides a safe starting point for teams that want to build a TradingAgents-powered research or decision workflow without copying the entire framework repository into a new service.
