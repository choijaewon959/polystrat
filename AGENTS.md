# Codex Guide

This repository is a lean Polymarket strategy lab. Keep changes small, testable, and compatible with
backtest, paper, and live modes.

## Development Rules

- Put strategy logic in `src/polystrat/strategies/`.
- Strategies should depend on `polystrat.core` models, not directly on brokers or adapters.
- Data connectors live in `src/polystrat/adapters/`.
- Execution runners live in `src/polystrat/execution/`.
- Risk controls live in `src/polystrat/risk/` and should be reusable across runners.
- Add focused tests in `tests/` for every new strategy or shared component.
- Do not place private keys, wallet addresses, raw fills, or account data in git.

## Common Commands

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
polystrat list-strategies
polystrat backtest --strategy simple_edge --data data/sample/market_ticks.csv
polystrat paper --strategy simple_edge --data data/sample/market_ticks.csv
```

## Strategy Contract

Each strategy implements `Strategy.generate_signals(snapshot, portfolio)` and returns zero or more
`OrderIntent` objects. Runners are responsible for sizing limits, fills, logging, and mode-specific
execution.
