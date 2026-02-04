from datetime import datetime
from sqlalchemy import TIMESTAMP, Index
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base, pk, created_at


class Weather(Base):
    id: Mapped[pk]
    city: Mapped[str] = mapped_column()
    temperature: Mapped[float] = mapped_column()
    feels_like: Mapped[float] = mapped_column(nullable=True)
    humidity: Mapped[int] = mapped_column(nullable=True)
    pressure: Mapped[int] = mapped_column(nullable=True)
    wind_speed: Mapped[float] = mapped_column(nullable=True)
    description: Mapped[str] = mapped_column(nullable=True)

    timestamp: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True))
    created_at: Mapped[created_at]

    __table_args__ = (
        Index("idx_timestamp", "timestamp", postgresql_using="btree"),
        Index("idx_city_timestamp", "city", "timestamp", postgresql_using="btree"),
        Index("idx_created_at", "created_at", postgresql_using="btree"),
    )
