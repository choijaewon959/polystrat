from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from polystrat.config import TradingLimits
from polystrat.data import load_market_snapshots
from polystrat.execution import BacktestRunner, PaperRunner
from polystrat.risk import RiskManager
from polystrat.strategies import STRATEGIES, build_strategy

app = typer.Typer(help="Research, backtest, and simulate Polymarket strategies.")
console = Console()


def _risk_from_env() -> RiskManager:
    limits = TradingLimits()
    return RiskManager(
        max_position_usd=limits.max_position_usd,
        max_order_usd=limits.max_order_usd,
    )


@app.command("list-strategies")
def list_strategies() -> None:
    """Show available strategy IDs."""
    table = Table("Strategy", "Class")
    for name, cls in sorted(STRATEGIES.items()):
        table.add_row(name, cls.__name__)
    console.print(table)


@app.command()
def backtest(
    strategy: str = typer.Option(..., help="Registered strategy ID."),
    data: Path = typer.Option(..., exists=True, readable=True, help="CSV snapshots file."),
    starting_cash: float = typer.Option(1_000.0, min=1.0),
) -> None:
    """Run a CSV backtest."""
    snapshots = load_market_snapshots(data)
    runner = BacktestRunner(build_strategy(strategy), _risk_from_env(), starting_cash=starting_cash)
    result = runner.run(snapshots)

    table = Table("Metric", "Value")
    table.add_row("fills", str(len(result.fills)))
    table.add_row("rejected_orders", str(result.rejected_orders))
    table.add_row("ending_value", f"{result.ending_value:.2f}")
    table.add_row("pnl", f"{result.pnl:.2f}")
    console.print(table)


@app.command()
def paper(
    strategy: str = typer.Option(..., help="Registered strategy ID."),
    data: Path = typer.Option(..., exists=True, readable=True, help="CSV snapshots file."),
    starting_cash: float = typer.Option(1_000.0, min=1.0),
) -> None:
    """Replay snapshots through the paper runner."""
    snapshots = load_market_snapshots(data)
    runner = PaperRunner(build_strategy(strategy), _risk_from_env(), starting_cash=starting_cash)

    total_fills = 0
    marks: dict[str, float] = {}
    for snapshot in snapshots:
        marks[snapshot.asset_id] = snapshot.mid
        total_fills += len(runner.on_snapshot(snapshot))

    table = Table("Metric", "Value")
    table.add_row("fills", str(total_fills))
    table.add_row("cash", f"{runner.portfolio.cash:.2f}")
    table.add_row("marked_value", f"{runner.portfolio.mark_value(marks):.2f}")
    console.print(table)


if __name__ == "__main__":
    app()
