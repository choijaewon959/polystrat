from __future__ import annotations

from abc import ABC, abstractmethod

from polystrat.core.models import MarketSnapshot, OrderIntent, Portfolio


class Strategy(ABC):
    """Base contract shared by backtest, paper, and live runners."""

    strategy_id: str

    @abstractmethod
    def generate_signals(
        self,
        snapshot: MarketSnapshot,
        portfolio: Portfolio,
    ) -> list[OrderIntent]:
        """Return desired order intents for the latest market snapshot."""
