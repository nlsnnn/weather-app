# AI generated code
import asyncio
import random
from datetime import datetime, timedelta, timezone

from app.core.db.helper import db_helper
from app.crud.weather import create_weather, get_recent_weather


CITY = "Almetyevsk"
RECORDS_COUNT = 500
INTERVAL_MINUTES = 60


def generate_realistic_weather_data(base_time: datetime, index: int):
    """
    Генерирует реалистичные данные о погоде.

    Температура изменяется плавно в течение дня с небольшими вариациями.
    """
    # Базовая температура зависит от времени суток
    hour = base_time.hour
    if 6 <= hour < 12:
        base_temp = random.uniform(0, 8)  # утро
    elif 12 <= hour < 18:
        base_temp = random.uniform(8, 15)  # день
    elif 18 <= hour < 22:
        base_temp = random.uniform(3, 10)  # вечер
    else:
        base_temp = random.uniform(-2, 5)  # ночь

    # Небольшая вариация
    temperature = round(base_temp + random.uniform(-2, 2), 1)
    feels_like = round(temperature - random.uniform(0, 3), 1)

    # Влажность: 40-90%
    humidity = random.randint(40, 90)

    # Давление: 740-770 мм рт.ст. (987-1027 гПа)
    pressure = random.randint(987, 1027)

    # Скорость ветра: 0-25 км/ч
    wind_speed = round(random.uniform(0, 25), 1)

    # Вероятность осадков зависит от влажности
    if humidity > 70:
        description = random.choice(["Облачно", "Пасмурно", "Небольшой дождь", "Туман"])
    else:
        description = random.choice(["Ясно", "Облачно", "Переменная облачность"])

    return {
        "city": CITY,
        "temperature": temperature,
        "feels_like": feels_like,
        "humidity": humidity,
        "pressure": pressure,
        "wind_speed": wind_speed,
        "description": description,
    }


async def seed_weather_data():
    """Заполняет БД тестовыми данными."""

    print("🌤️  Начинаю заполнение БД тестовыми данными...")
    print(f"📍 Город: {CITY}")
    print(f"📊 Количество записей: {RECORDS_COUNT}")
    print(f"⏰ Интервал: {INTERVAL_MINUTES} минут")
    print()

    # Проверяем количество записей в БД
    async with db_helper.session_maker() as session:
        existing_records = await get_recent_weather(session, limit=51, city=CITY)
        if len(existing_records) > 50:
            print(f"ℹ️  В БД уже есть {len(existing_records)} записей для города {CITY}.")
            print("⚠️  Заполнение БД не требуется (больше 50 записей).")
            print()
            return

    # Начальное время
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(minutes=RECORDS_COUNT * INTERVAL_MINUTES)

    print(
        f"📅 Период: {start_time.strftime('%Y-%m-%d %H:%M UTC')} → {end_time.strftime('%Y-%m-%d %H:%M UTC')}"
    )
    print()

    async with db_helper.session_maker() as session:
        created_count = 0

        for i in range(RECORDS_COUNT):
            # timestamp для этой записи
            timestamp = start_time + timedelta(minutes=i * INTERVAL_MINUTES)

            # Генерируем реалистичные данные
            weather_data = generate_realistic_weather_data(timestamp, i)

            try:
                # Создаём запись в БД
                await create_weather(
                    session=session, timestamp=timestamp, **weather_data
                )

                created_count += 1

                # Прогресс
                if (i + 1) % 10 == 0 or (i + 1) == RECORDS_COUNT:
                    print(f"✅ Создано {created_count}/{RECORDS_COUNT} записей...")

            except Exception as e:
                print(f"❌ Ошибка при создании записи #{i + 1}: {e}")

        print()
        print(f"🎉 Готово! Создано {created_count} записей о погоде.")
        print()
        print("📈 Примеры созданных данных:")
        print(f"   • Первая запись: {start_time.strftime('%Y-%m-%d %H:%M UTC')}")
        print(f"   • Последняя запись: {timestamp.strftime('%Y-%m-%d %H:%M UTC')}")
        print()


async def main():
    """Точка входа."""
    try:
        await seed_weather_data()
    except KeyboardInterrupt:
        print("\n⚠️  Прервано пользователем")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
