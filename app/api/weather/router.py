from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException, status, Query

from app.core.schemas.weather import WeatherResponse
from app.core.dependencies.db import DependsSession
from app.api.weather.service import WeatherService


router = APIRouter(prefix="/weather", tags=["Weather"])


@router.get("/latest", response_model=WeatherResponse)
async def get_latest_weather(
    session: DependsSession,
    city: Optional[str] = Query(None, description="Фильтр по городу"),
):
    """
    Получает последнюю запись о погоде из БД.
    """
    weather = await WeatherService.get_latest(session, city)
    if not weather:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No weather data found",
        )
    return WeatherResponse.model_validate(weather)


@router.get("/recent", response_model=list[WeatherResponse])
async def get_recent_weather(
    session: DependsSession,
    limit: int = Query(50, ge=1, le=1000, description="Количество записей"),
    city: Optional[str] = Query(None, description="Фильтр по городу"),
):
    """
    Получает N последних записей о погоде из БД.
    """
    weather_list = await WeatherService.get_recent(session, limit, city)
    return [WeatherResponse.model_validate(w) for w in weather_list]


@router.get("/range", response_model=list[WeatherResponse])
async def get_weather_by_date_range(
    session: DependsSession,
    date_from: datetime = Query(..., description="Начало периода (ISO 8601)"),
    date_to: datetime = Query(..., description="Конец периода (ISO 8601)"),
    city: Optional[str] = Query(None, description="Фильтр по городу"),
):
    """
    Получает записи о погоде за указанный период из БД.
    """
    if date_from > date_to:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="date_from must be less than or equal to date_to",
        )

    weather_list = await WeatherService.get_by_date_range(
        session, date_from, date_to, city
    )
    return [WeatherResponse.model_validate(w) for w in weather_list]
