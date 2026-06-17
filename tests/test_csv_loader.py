from pathlib import Path

import pytest

from polystrat.data import load_market_snapshots


def test_load_market_snapshots_from_sample_csv() -> None:
    snapshots = load_market_snapshots(Path("data/sample/market_ticks.csv"))

    assert len(snapshots) == 5
    assert snapshots[0].asset_id == "yes-token"
    assert snapshots[0].spread == pytest.approx(0.02)
