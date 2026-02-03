from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.weather import (
    get_latest_weather,
    get_recent_weather,
    get_weather_by_date_range,
)
from app.core.models.weather import Weather


class WeatherService:
    @staticmethod
    async def get_latest(
        session: AsyncSession, city: str | None = None
    ) -> Weather | None:
        """Получает последнюю запись о погоде из БД."""
        return await get_latest_weather(session, city)

    @staticmethod
    async def get_recent(
        session: AsyncSession, limit: int = 50, city: str | None = None
    ) -> list[Weather]:
        """Получает N последних записей о погоде из БД."""
        return await get_recent_weather(session, limit, city)

    @staticmethod
    async def get_by_date_range(
        session: AsyncSession,
        date_from: datetime,
        date_to: datetime,
        city: str | None = None,
    ) -> list[Weather]:
        """Получает записи о погоде за период из БД."""
        return await get_weather_by_date_range(session, date_from, date_to, city)
