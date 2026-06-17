from __future__ import annotations

import httpx


class PolymarketGammaClient:
    """Small Gamma API client for market discovery.

    Keep live CLOB signing and order placement in a separate broker implementation before enabling
    production trading.
    """

    def __init__(
        self,
        base_url: str = "https://gamma-api.polymarket.com",
        timeout: float = 10.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def get_markets(self, *, limit: int = 20, active: bool = True) -> list[dict]:
        response = httpx.get(
            f"{self.base_url}/markets",
            params={"limit": limit, "active": str(active).lower()},
            timeout=self.timeout,
        )
        response.raise_for_status()
        payload = response.json()
        if isinstance(payload, list):
            return payload
        return payload.get("markets", [])
