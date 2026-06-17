from __future__ import annotations

from polystrat.brokers.paper import PaperBroker
from polystrat.core.models import Fill, MarketSnapshot, Portfolio
from polystrat.core.strategy import Strategy
from polystrat.risk.manager import RiskManager


class PaperRunner:
    def __init__(
        self,
        strategy: Strategy,
        risk: RiskManager,
        starting_cash: float = 1_000.0,
    ) -> None:
        self.strategy = strategy
        self.risk = risk
        self.portfolio = Portfolio(cash=starting_cash)
        self.broker = PaperBroker(self.portfolio)

    def on_snapshot(self, snapshot: MarketSnapshot) -> list[Fill]:
        fills: list[Fill] = []
        for order in self.strategy.generate_signals(snapshot, self.portfolio):
            decision = self.risk.check(order, self.portfolio, snapshot.mid)
            if decision.accepted:
                fill = self.broker.submit(order, snapshot)
                if fill is not None:
                    fills.append(fill)
        return fills
