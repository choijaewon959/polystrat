from datetime import UTC, datetime

from polystrat.core import MarketSnapshot, OrderSide, Portfolio
from polystrat.strategies.simple_edge import SimpleEdgeStrategy


def test_simple_edge_buys_when_fair_value_exceeds_ask() -> None:
    strategy = SimpleEdgeStrategy(fair_value=0.60, min_edge=0.03, quantity=5)
    snapshot = MarketSnapshot(
        timestamp=datetime(2026, 1, 1, tzinfo=UTC),
        market_id="m1",
        asset_id="a1",
        question="Question?",
        outcome="YES",
        bid=0.50,
        ask=0.55,
        mid=0.525,
    )

    orders = strategy.generate_signals(snapshot, Portfolio(cash=100))

    assert len(orders) == 1
    assert orders[0].side == OrderSide.BUY
    assert orders[0].limit_price == 0.55


def test_simple_edge_sells_existing_position_when_bid_is_rich() -> None:
    strategy = SimpleEdgeStrategy(fair_value=0.50, min_edge=0.03, quantity=5)
    snapshot = MarketSnapshot(
        timestamp=datetime(2026, 1, 1, tzinfo=UTC),
        market_id="m1",
        asset_id="a1",
        question="Question?",
        outcome="YES",
        bid=0.55,
        ask=0.57,
        mid=0.56,
    )
    portfolio = Portfolio(cash=100, positions={"a1": 3})

    orders = strategy.generate_signals(snapshot, portfolio)

    assert len(orders) == 1
    assert orders[0].side == OrderSide.SELL
    assert orders[0].quantity == 3
