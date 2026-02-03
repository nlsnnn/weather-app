from datetime import datetime
from pydantic import BaseModel, ConfigDict


class WeatherBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    city: str
    temperature: float
    feels_like: float | None
    humidity: int | None
    pressure: int | None
    wind_speed: float | None
    description: str | None
    timestamp: datetime


class WeatherResponse(WeatherBase):
    id: int
    created_at: datetime


class WeatherCurrentResponse(WeatherBase):
    pass
