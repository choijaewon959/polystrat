from __future__ import annotations

from dataclasses import dataclass

from polystrat.core.models import OrderIntent, OrderSide, Portfolio


@dataclass(frozen=True)
class RiskDecision:
    accepted: bool
    reason: str = ""


class RiskManager:
    def __init__(self, max_position_usd: float, max_order_usd: float) -> None:
        self.max_position_usd = max_position_usd
        self.max_order_usd = max_order_usd

    def check(self, order: OrderIntent, portfolio: Portfolio, mark_price: float) -> RiskDecision:
        if order.quantity <= 0:
            return RiskDecision(False, "quantity must be positive")

        order_price = order.limit_price or mark_price
        order_notional = order.quantity * order_price
        if order_notional > self.max_order_usd:
            return RiskDecision(False, "order notional exceeds max_order_usd")

        current_position = portfolio.position(order.asset_id)
        signed_qty = order.quantity if order.side == OrderSide.BUY else -order.quantity
        next_notional = abs((current_position + signed_qty) * mark_price)
        if next_notional > self.max_position_usd:
            return RiskDecision(False, "position notional exceeds max_position_usd")

        if order.side == OrderSide.BUY and order_notional > portfolio.cash:
            return RiskDecision(False, "insufficient cash")

        return RiskDecision(True)
