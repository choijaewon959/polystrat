from __future__ import annotations

from pathlib import Path

import pandas as pd

from polystrat.core.models import MarketSnapshot


def load_market_snapshots(path: str | Path) -> list[MarketSnapshot]:
    frame = pd.read_csv(path, parse_dates=["timestamp"])
    required = {"timestamp", "market_id", "asset_id", "question", "outcome", "bid", "ask", "mid"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    snapshots: list[MarketSnapshot] = []
    for row in frame.itertuples(index=False):
        snapshots.append(
            MarketSnapshot(
                timestamp=row.timestamp.to_pydatetime(),
                market_id=str(row.market_id),
                asset_id=str(row.asset_id),
                question=str(row.question),
                outcome=str(row.outcome),
                bid=float(row.bid),
                ask=float(row.ask),
                mid=float(row.mid),
                volume=float(getattr(row, "volume", 0.0)),
            )
        )
    return snapshots
