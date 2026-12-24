from datetime import UTC, datetime

from sqlmodel import Field, SQLModel


class CryptoCurrency(SQLModel, table=True):
    __tablename__ = "crypto_currencies"
    
    id: int | None = Field(default=None, primary_key=True)
    ticker: str = Field(index=True)
    index_price: float
    instrument_name: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
