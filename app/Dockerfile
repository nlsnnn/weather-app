FROM python:3.12-slim

WORKDIR /code

RUN pip install --no-cache-dir poetry==2.3.2

COPY pyproject.toml poetry.lock* ./

RUN poetry config virtualenvs.create false

RUN poetry install --no-interaction --no-ansi --no-root

COPY . ./app

EXPOSE 8000

CMD ["sh", "/code/app/start.sh"]
