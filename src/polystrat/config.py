from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="POLYMARKET_", extra="ignore")

    clob_base_url: str = "https://clob.polymarket.com"
    gamma_base_url: str = "https://gamma-api.polymarket.com"
    private_key: str | None = None
    funder_address: str | None = None
    chain_id: int = 137


class TradingLimits(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="POLYSTRAT_", extra="ignore")

    mode: str = "paper"
    max_position_usd: float = Field(default=100.0, gt=0)
    max_order_usd: float = Field(default=25.0, gt=0)
