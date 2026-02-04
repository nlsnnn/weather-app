set -e

alembic -c app/alembic.ini upgrade head

python -m app.scripts.seed_weather_data

exec uvicorn app.main:app --host 0.0.0.0 --port 8000 