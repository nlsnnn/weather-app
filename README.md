# Weather App - Фуллстек приложение для мониторинга погоды

Полнофункциональное веб-приложение для отслеживания погоды в Альметьевске с автоматическим обновлением каждый час.

## Архитектура

- **Backend**: FastAPI + PostgreSQL + SQLAlchemy
- **Frontend**: React JS + Vite + Tailwind CSS
- **Worker**: Автоматическое обновление погоды каждые 60 минут
- **Nginx**: Reverse proxy для frontend и backend
- **Docker**: Контейнеризация всех сервисов

## Быстрый старт

### Запуск

1. **Клонируйте репозиторий**

```bash
git clone https://github.com/nlsnnn/weather-app.git
cd weather-app
```

2. **Настройте переменные окружения**

```bash
cp .env.example .env 
vim .env
```

Замените API ключ от WeatherAPI.com

3. **Запустите все сервисы**

```bash
docker-compose up -d
```

4. **Откройте в браузере**

- Приложение: http://localhost
- Backend API: http://localhost/api/weather/latest
- Swagger документация: http://localhost/docs (Debug)

### Остановка

```bash
docker-compose down
```

Для удаления данных БД:

```bash
docker-compose down -v
```

## Разработка

### Локальная разработка без Docker

**Backend:**

```bash
cd app
poetry install
cd ../
make alembic-up
make run
python worker.py  # В отдельном терминале
```

**Frontend:**

```bash
cd frontend
npm install
npm run dev
```

