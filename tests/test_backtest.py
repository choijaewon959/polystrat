from pathlib import Path

from polystrat.data import load_market_snapshots
from polystrat.execution import BacktestRunner
from polystrat.risk import RiskManager
from polystrat.strategies.simple_edge import SimpleEdgeStrategy


def test_backtest_runs_and_marks_portfolio() -> None:
    snapshots = load_market_snapshots(Path("data/sample/market_ticks.csv"))
    runner = BacktestRunner(
        SimpleEdgeStrategy(fair_value=0.55, min_edge=0.03, quantity=10),
        RiskManager(max_position_usd=100, max_order_usd=25),
        starting_cash=100,
    )

    result = runner.run(snapshots)

    assert len(result.fills) >= 1
    assert result.ending_value > 0
