from datetime import datetime
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.models.weather import Weather


async def create_weather(
    session: AsyncSession,
    city: str,
    temperature: float,
    timestamp: datetime,
    feels_like: float | None = None,
    humidity: int | None = None,
    pressure: int | None = None,
    wind_speed: float | None = None,
    description: str | None = None,
) -> Weather:
    """Создает новую запись о погоде в БД"""
    weather = Weather(
        city=city,
        temperature=temperature,
        feels_like=feels_like,
        humidity=humidity,
        pressure=pressure,
        wind_speed=wind_speed,
        description=description,
        timestamp=timestamp,
    )
    session.add(weather)
    await session.commit()
    await session.refresh(weather)
    return weather


async def get_latest_weather(
    session: AsyncSession, city: str | None = None
) -> Weather | None:
    """Получает последнюю запись о погоде, с возможностью фильтровать по городу"""
    stmt = select(Weather).order_by(desc(Weather.timestamp))

    if city:
        stmt = stmt.where(Weather.city.ilike(f"%{city}%"))

    result = await session.execute(stmt)
    return result.scalars().first()


async def get_recent_weather(
    session: AsyncSession, limit: int = 50, city: str | None = None
) -> list[Weather]:
    """Получает N последних записей о погоде, с возможностью фильтровать по городу"""
    stmt = select(Weather).order_by(desc(Weather.timestamp)).limit(limit)

    if city:
        stmt = stmt.where(Weather.city.ilike(f"%{city}%"))

    result = await session.execute(stmt)
    return list(result.scalars().all())


async def get_weather_by_date_range(
    session: AsyncSession,
    date_from: datetime,
    date_to: datetime,
    city: str | None = None,
) -> list[Weather]:
    """Получает записи о погоде за указанный период, с возможностью фильтровать по городу"""
    stmt = (
        select(Weather)
        .where(
            Weather.timestamp >= date_from.replace(tzinfo=None),
            Weather.timestamp <= date_to.replace(tzinfo=None),
        )
        .order_by(desc(Weather.timestamp))
    )

    if city:
        stmt = stmt.where(Weather.city.ilike(f"%{city}%"))

    result = await session.execute(stmt)
    return list(result.scalars().all())
