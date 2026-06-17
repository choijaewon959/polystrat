from __future__ import annotations

from polystrat.core.models import Fill, MarketSnapshot, OrderIntent, OrderSide, Portfolio


class PaperBroker:
    """Immediate-fill simulator using snapshot bid/ask prices."""

    def __init__(self, portfolio: Portfolio, fee_rate: float = 0.0) -> None:
        self.portfolio = portfolio
        self.fee_rate = fee_rate
        self.fills: list[Fill] = []

    def submit(self, order: OrderIntent, snapshot: MarketSnapshot) -> Fill | None:
        fill_price = snapshot.ask if order.side == OrderSide.BUY else snapshot.bid
        if order.limit_price is not None:
            if order.side == OrderSide.BUY and order.limit_price < fill_price:
                return None
            if order.side == OrderSide.SELL and order.limit_price > fill_price:
                return None

        fee = order.quantity * fill_price * self.fee_rate
        fill = Fill(
            timestamp=snapshot.timestamp,
            strategy_id=order.strategy_id,
            market_id=order.market_id,
            asset_id=order.asset_id,
            side=order.side,
            quantity=order.quantity,
            price=fill_price,
            fee=fee,
        )
        self.portfolio.apply_fill(fill)
        self.fills.append(fill)
        return fill
