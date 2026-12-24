from typing import TYPE_CHECKING

from sqlmodel import col, select

from src.crypto.models import CryptoCurrency
from src.crypto.service import TickerPrice

if TYPE_CHECKING:
    from collections.abc import Sequence
    from datetime import datetime

    from sqlmodel.ext.asyncio.session import AsyncSession


async def get_all_data(session: AsyncSession, ticker: str) -> Sequence[CryptoCurrency]:
    result = await session.exec(
        select(CryptoCurrency).where(col(CryptoCurrency.ticker) == ticker)
    )
    return result.all()


async def get_last_price(session: AsyncSession, ticker: str) -> CryptoCurrency | None:
    result = await session.exec(
        select(CryptoCurrency)
        .where(col(CryptoCurrency.ticker) == ticker)
        .order_by(col(CryptoCurrency.created_at).desc())
        .limit(1)
    )
    return result.first()


async def get_ticker_with_date_filter(
    session: AsyncSession,
    ticker: str,
    date_start: datetime,
    date_end: datetime,
) -> Sequence[CryptoCurrency]:
    result = await session.exec(
        select(CryptoCurrency).where(
            col(CryptoCurrency.ticker) == ticker,
            col(CryptoCurrency.created_at) >= date_start,
            col(CryptoCurrency.created_at) <= date_end,
        )
    )
    return result.all()


async def add_crypto_data(session: AsyncSession, data: dict[str, TickerPrice]) -> None:
    session.add_all(
        CryptoCurrency(
            ticker=ticker,
            index_price=item.index_price,
            instrument_name=item.instrument_name,
        )
        for ticker, item in data.items()
    )
    await session.commit()
