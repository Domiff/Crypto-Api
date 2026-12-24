from collections.abc import (
    AsyncGenerator,  # noqa
)
from typing import Annotated

from fastapi import Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

from src.core.config import settings

fast_api_engine = create_async_engine(settings.db.DB_URL)
async_session = async_sessionmaker(
    fast_api_engine, expire_on_commit=False, class_=AsyncSession
)


async def get_session() -> AsyncGenerator[AsyncSession]:
    async with async_session() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]


async def ping_database() -> bool:
    try:
        async with async_session() as session:
            await session.exec(text("SELECT 1"))
        return True
    except Exception:
        return False
