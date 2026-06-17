# Architecture

The project is organized around one rule: strategy code should be reusable across backtest, paper,
and live execution.

## Flow

```mermaid
flowchart LR
    Data[Market Data] --> Snapshot[MarketSnapshot]
    Snapshot --> Strategy[Strategy]
    Portfolio[Portfolio] --> Strategy
    Strategy --> Intent[OrderIntent]
    Intent --> Risk[RiskManager]
    Risk --> Broker[Broker]
    Broker --> Fill[Fill]
    Fill --> Portfolio
```

## Modes

- Backtest: replay historical snapshots from CSV.
- Paper: replay or stream snapshots and fill in a simulated broker.
- Live: wire a broker to Polymarket CLOB signing and order APIs after credentials and safety checks
  are ready.

## Recommended Strategy Lifecycle

1. Prototype signal logic in a strategy class.
2. Add deterministic unit tests.
3. Backtest on clean historical snapshots.
4. Run paper simulation with the same strategy.
5. Add live adapter-specific integration tests before placing real orders.
