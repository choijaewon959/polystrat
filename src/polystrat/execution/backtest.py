from __future__ import annotations

from dataclasses import dataclass, field

from polystrat.brokers.paper import PaperBroker
from polystrat.core.models import Fill, MarketSnapshot, Portfolio
from polystrat.core.strategy import Strategy
from polystrat.risk.manager import RiskManager


@dataclass(frozen=True)
class BacktestResult:
    starting_cash: float
    ending_value: float
    fills: list[Fill] = field(default_factory=list)
    rejected_orders: int = 0

    @property
    def pnl(self) -> float:
        return self.ending_value - self.starting_cash


class BacktestRunner:
    def __init__(
        self,
        strategy: Strategy,
        risk: RiskManager,
        starting_cash: float = 1_000.0,
    ) -> None:
        self.strategy = strategy
        self.risk = risk
        self.starting_cash = starting_cash

    def run(self, snapshots: list[MarketSnapshot]) -> BacktestResult:
        portfolio = Portfolio(cash=self.starting_cash)
        broker = PaperBroker(portfolio)
        rejected = 0
        marks: dict[str, float] = {}

        for snapshot in snapshots:
            marks[snapshot.asset_id] = snapshot.mid
            orders = self.strategy.generate_signals(snapshot, portfolio)
            for order in orders:
                decision = self.risk.check(order, portfolio, snapshot.mid)
                if not decision.accepted:
                    rejected += 1
                    continue
                broker.submit(order, snapshot)

        return BacktestResult(
            starting_cash=self.starting_cash,
            ending_value=portfolio.mark_value(marks),
            fills=broker.fills,
            rejected_orders=rejected,
        )
