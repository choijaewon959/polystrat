from __future__ import annotations

from polystrat.core.strategy import Strategy
from polystrat.strategies.simple_edge import SimpleEdgeStrategy

STRATEGIES: dict[str, type[Strategy]] = {
    "simple_edge": SimpleEdgeStrategy,
}


def build_strategy(name: str) -> Strategy:
    try:
        return STRATEGIES[name]()
    except KeyError as exc:
        available = ", ".join(sorted(STRATEGIES))
        raise ValueError(f"Unknown strategy {name!r}. Available: {available}") from exc
