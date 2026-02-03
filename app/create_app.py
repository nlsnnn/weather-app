from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import register_routers
from app.core.db import db_helper
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Запуск приложения
    yield

    # Завершение приложения
    await db_helper.dispose()


def create_fastapi_app():
    app = FastAPI(
        lifespan=lifespan,
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
    )

    register_routers(app)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",
            "http://localhost",
            "http://frontend",
            "http://frontend:80",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app
