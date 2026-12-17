# ${{ values.name }}

${{ values.description }}

This repository was scaffolded from the `tradingagents-workspace` software template in the TradingAgents project.

## What you get

- a minimal Python package that depends on `tradingagents`
- a starter runner wired to `TradingAgentsGraph`
- a software catalog descriptor in `catalog-info.yaml`
- starter TechDocs content for maintainers

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
cp .env.example .env
```

Fill in the provider credentials required by your chosen LLM provider and market-data sources before running the sample.

## Run the example

```bash
python -m ${{ values.packageName }}.main
```

By default the sample uses ticker `${{ values.defaultTicker }}` and LLM provider `${{ values.llmProvider }}`.

## Repository structure

- `src/${{ values.packageName }}/` — Python package with the sample strategy runner
- `catalog-info.yaml` — Backstage / RHDH component metadata
- `mkdocs.yml` and `docs/` — maintainer-facing TechDocs content
