import httpx
import logging

from datetime import datetime, timezone

from app.core.config import settings
from app.core.schemas.weather import WeatherBase


logger = logging.getLogger(__name__)


class WeatherAPIClient:
    """Клиент для работы с WeatherAPI.com"""

    def __init__(self):
        self.api_key = settings.weather_api.api_key
        self.base_url = settings.weather_api.base_url
        self.timeout = 10.0

    async def get_current_weather(self, city: str) -> WeatherBase:
        """
        Получает текущую погоду для указанного города.
        """
        url = f"{self.base_url}/current.json"
        params = {
            "key": self.api_key,
            "q": city,
            "lang": "ru",
        }

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()

                if "current" not in data or "location" not in data:
                    raise ValueError("Invalid API response structure")

                current = data["current"]
                location = data["location"]

                localtime_epoch = location.get("localtime_epoch")
                timestamp_utc = datetime.fromtimestamp(localtime_epoch, tz=timezone.utc)

                return WeatherBase(
                    city=location.get("name", city),
                    temperature=current.get("temp_c"),
                    feels_like=current.get("feelslike_c"),
                    humidity=current.get("humidity"),
                    pressure=current.get("pressure_mb"),
                    wind_speed=current.get("wind_kph"),
                    description=current.get("condition", {}).get("text"),
                    timestamp=timestamp_utc,
                )

            except httpx.TimeoutException:
                logger.error(f"Timeout while fetching weather for {city}")
                raise
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error while fetching weather for {city}: {e}")
                raise
            except Exception as e:
                logger.error(f"Unexpected error while fetching weather for {city}: {e}")
                raise


weather_api_client = WeatherAPIClient()
