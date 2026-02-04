import asyncio
import logging
from datetime import datetime, timezone

from app.core.db.helper import db_helper
from app.core.config import settings
from app.api.weather.service import WeatherService


# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


async def fetch_and_save_weather():
    """
    Получает погоду для default_city из WeatherAPI и сохраняет в БД.
    """
    city = settings.weather_api.default_city
    try:
        async with db_helper.session_maker() as session:
            weather = await WeatherService.fetch_and_save_weather(session, city)
            logger.info(
                f"Successfully fetched and saved weather for {city}: "
                f"temp={weather.temperature}°C, humidity={weather.humidity}%, "
                f"timestamp={weather.timestamp}"
            )
    except Exception as e:
        logger.error(f"Failed to fetch and save weather for {city}: {e}")


async def main():
    """
    Воркер каждый час получает и сохраняет погоду.
    """
    logger.info(
        f"Weather worker started. Fetch weather for '{settings.weather_api.default_city}' every 1 hour."
    )
    sleep_in_seconds = 60 * 60  # 1 час

    # Проверка последней записи в БД при запуске
    try:
        async with db_helper.session_maker() as session:
            last_weather = await WeatherService.get_latest(
                session, settings.weather_api.default_city
            )

            if last_weather:
                now = datetime.now(timezone.utc)
                time_since_last = (now - last_weather.timestamp).total_seconds()

                if time_since_last < sleep_in_seconds:
                    sleep_time = sleep_in_seconds - time_since_last
                    logger.info(
                        f"Last weather record was {int(time_since_last)} seconds ago. "
                        f"Sleeping for {int(sleep_time)} seconds until next fetch..."
                    )
                    await asyncio.sleep(sleep_time)
    except Exception as e:
        logger.warning(f"Could not check last weather record: {e}.")

    while True:
        try:
            await fetch_and_save_weather()
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}")

        logger.info("Waiting 1 hour until next fetch...")
        await asyncio.sleep(sleep_in_seconds)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Weather worker stopped by user")
    except Exception as e:
        logger.error(f"Weather worker crashed: {e}")
        raise
