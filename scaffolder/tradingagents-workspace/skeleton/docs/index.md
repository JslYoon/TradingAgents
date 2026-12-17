# ${{ values.name }}

## Overview

${{ values.description }}

## Owner

`${{ values.owner }}`

## Development

1. Create a virtual environment.
2. Install the package with `pip install -e .`.
3. Copy `.env.example` to `.env` and add provider credentials.
4. Run the sample module with `python -m ${{ values.packageName }}.main`.

## Notes

This repository is a starter workspace for building TradingAgents-powered research or execution flows. Extend the runner, configuration, and package layout to match your team's use case.
