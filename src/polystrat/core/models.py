from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum


class OrderSide(StrEnum):
    BUY = "buy"
    SELL = "sell"


class OrderType(StrEnum):
    MARKET = "market"
    LIMIT = "limit"


@dataclass(frozen=True)
class MarketSnapshot:
    timestamp: datetime
    market_id: str
    asset_id: str
    question: str
    outcome: str
    bid: float
    ask: float
    mid: float
    volume: float = 0.0

    @property
    def spread(self) -> float:
        return max(0.0, self.ask - self.bid)


@dataclass(frozen=True)
class OrderIntent:
    strategy_id: str
    market_id: str
    asset_id: str
    side: OrderSide
    quantity: float
    order_type: OrderType = OrderType.LIMIT
    limit_price: float | None = None
    reason: str = ""

    @property
    def notional(self) -> float:
        price = self.limit_price or 0.0
        return self.quantity * price


@dataclass(frozen=True)
class Fill:
    timestamp: datetime
    strategy_id: str
    market_id: str
    asset_id: str
    side: OrderSide
    quantity: float
    price: float
    fee: float = 0.0

    @property
    def notional(self) -> float:
        return self.quantity * self.price


@dataclass
class Portfolio:
    cash: float
    positions: dict[str, float] = field(default_factory=dict)
    realized_pnl: float = 0.0

    def position(self, asset_id: str) -> float:
        return self.positions.get(asset_id, 0.0)

    def mark_value(self, marks: dict[str, float] | None = None) -> float:
        marks = marks or {}
        return self.cash + sum(
            qty * marks.get(asset_id, 0.0) for asset_id, qty in self.positions.items()
        )

    def apply_fill(self, fill: Fill) -> None:
        signed_qty = fill.quantity if fill.side == OrderSide.BUY else -fill.quantity
        signed_cash = -fill.notional if fill.side == OrderSide.BUY else fill.notional
        self.positions[fill.asset_id] = self.position(fill.asset_id) + signed_qty
        self.cash += signed_cash - fill.fee
