# Polymarket Strategies

A lean framework for building multiple Polymarket trading strategies with one shared path from
research to backtesting, mock paper simulation, and live execution.

## What This Gives You

- A small strategy interface that is easy to test.
- Shared market, order, fill, and portfolio models.
- CSV backtesting for fast iteration.
- Paper simulation with realistic cash and position accounting.
- Risk checks that run before orders are accepted.
- Polymarket adapter boundaries for market data and live trading integration.
- Codex-friendly repo guidance in `AGENTS.md`.

## Project Layout

```text
src/polystrat/
  adapters/      Polymarket and file data connectors
  brokers/       Paper and live broker implementations
  core/          Shared domain models and strategy interface
  data/          Dataset loading and normalization
  execution/     Backtest, paper, and live runners
  risk/          Position and order guardrails
  strategies/    Your deployable strategies
tests/           Focused unit tests
configs/         Strategy and environment config
data/sample/     Safe toy data for examples
```

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
polystrat list-strategies
polystrat backtest --strategy simple_edge --data data/sample/market_ticks.csv
polystrat paper --strategy simple_edge --data data/sample/market_ticks.csv
```

Copy `.env.example` to `.env` before wiring live trading credentials. Live trading is intentionally
guarded behind a separate broker adapter so research code never needs wallet secrets.

## Adding A Strategy

1. Create `src/polystrat/strategies/my_strategy.py`.
2. Subclass `Strategy`.
3. Return `OrderIntent` objects from `generate_signals`.
4. Register it in `src/polystrat/strategies/registry.py`.
5. Add tests in `tests/`.

The strategy should only care about snapshots and portfolio state. Backtest, paper, and live runners
handle the rest.
