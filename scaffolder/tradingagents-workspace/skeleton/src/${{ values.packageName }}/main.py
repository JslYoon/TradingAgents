from __future__ import annotations

import os
from datetime import date

from tradingagents.default_config import DEFAULT_CONFIG
from tradingagents.graph.trading_graph import TradingAgentsGraph


def build_config() -> dict:
    os.environ.setdefault("TRADINGAGENTS_LLM_PROVIDER", "${{ values.llmProvider }}")
    os.environ.setdefault("TRADINGAGENTS_MAX_DEBATE_ROUNDS", "${{ values.maxDebateRounds }}")
    os.environ.setdefault("TRADINGAGENTS_OUTPUT_LANGUAGE", "${{ values.outputLanguage }}")
    return DEFAULT_CONFIG.copy()


def main() -> None:
    ticker = os.getenv("TRADINGAGENTS_DEFAULT_TICKER", "${{ values.defaultTicker }}")
    trade_date = os.getenv("TRADINGAGENTS_TRADE_DATE", str(date.today()))

    graph = TradingAgentsGraph(debug=True, config=build_config())
    _, decision = graph.propagate(ticker, trade_date)
    print(decision)


if __name__ == "__main__":
    main()
