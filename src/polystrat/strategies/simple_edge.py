from __future__ import annotations

from dataclasses import dataclass

from polystrat.core.models import MarketSnapshot, OrderIntent, OrderSide, Portfolio
from polystrat.core.strategy import Strategy


@dataclass
class SimpleEdgeStrategy(Strategy):
    """Example strategy that buys when model fair value exceeds ask by a threshold."""

    strategy_id: str = "simple_edge"
    fair_value: float = 0.55
    min_edge: float = 0.03
    quantity: float = 10.0

    def generate_signals(
        self,
        snapshot: MarketSnapshot,
        portfolio: Portfolio,
    ) -> list[OrderIntent]:
        if self.fair_value - snapshot.ask >= self.min_edge:
            return [
                OrderIntent(
                    strategy_id=self.strategy_id,
                    market_id=snapshot.market_id,
                    asset_id=snapshot.asset_id,
                    side=OrderSide.BUY,
                    quantity=self.quantity,
                    limit_price=snapshot.ask,
                    reason="fair value above ask",
                )
            ]

        is_rich = snapshot.bid - self.fair_value >= self.min_edge
        if is_rich and portfolio.position(snapshot.asset_id) > 0:
            return [
                OrderIntent(
                    strategy_id=self.strategy_id,
                    market_id=snapshot.market_id,
                    asset_id=snapshot.asset_id,
                    side=OrderSide.SELL,
                    quantity=min(self.quantity, portfolio.position(snapshot.asset_id)),
                    limit_price=snapshot.bid,
                    reason="bid above fair value",
                )
            ]

        return []
