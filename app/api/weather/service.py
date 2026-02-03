from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.schemas.weather import WeatherBase
from app.crud.weather import (
    create_weather,
    get_latest_weather,
    get_recent_weather,
    get_weather_by_date_range,
)
from app.core.models.weather import Weather
from app.core.services.weather_api import weather_api_client


class WeatherService:
    @staticmethod
    async def fetch_and_save_weather(session: AsyncSession, city: str) -> Weather:
        """Получает текущую погоду и сохраняет в БД."""
        weather_data = await weather_api_client.get_current_weather(city)

        weather = await create_weather(
            session=session,
            city=weather_data.city,
            temperature=weather_data.temperature,
            feels_like=weather_data.feels_like,
            humidity=weather_data.humidity,
            pressure=weather_data.pressure,
            wind_speed=weather_data.wind_speed,
            description=weather_data.description,
            timestamp=weather_data.timestamp,
        )

        return weather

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

    @staticmethod
    async def get_current_weather(city: str) -> WeatherBase:
        """Получает текущую погоду без сохранения в БД."""
        return await weather_api_client.get_current_weather(city)
