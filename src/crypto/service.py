from typing import Self

import aiohttp
from sqlmodel import SQLModel

from src.core.config import settings


class TickerPrice(SQLModel):
    index_price: float
    instrument_name: str


class CryptoService:
    async def __aenter__(self) -> Self:
        self.session = aiohttp.ClientSession(base_url=settings.crypto.URL)
        return self

    async def __aexit__(self, exc_type, exc, traceback) -> None:
        await self.session.close()

    async def get_ticker(self, instrument_name: str) -> TickerPrice:
        async with self.session.get(
            "ticker", params={"instrument_name": instrument_name}
        ) as response:
            result = (await response.json())["result"]
            return TickerPrice(
                index_price=result["index_price"],
                instrument_name=result["instrument_name"],
            )
