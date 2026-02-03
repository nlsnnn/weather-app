__all__ = (
    "Base",
    "pk",
    "created_at",
    "updated_at",
    "Weather",
)

from app.core.models.base import Base, pk, created_at, updated_at
from app.core.models.weather import Weather
