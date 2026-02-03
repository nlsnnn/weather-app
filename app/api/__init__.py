from fastapi import FastAPI, APIRouter

from app.api.weather.router import router as weather_router


def register_routers(app: FastAPI):
    root_router = APIRouter(tags=["Root"])

    @root_router.get("/ping")
    async def ping():
        return {"message": "PONG"}

    app.include_router(root_router)
    app.include_router(weather_router)
