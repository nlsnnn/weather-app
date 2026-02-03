from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel


class DatabaseConfig(BaseModel):
    url: str


class WeatherAPIConfig(BaseModel):
    api_key: str
    base_url: str = "https://api.weatherapi.com/v1"
    default_city: str = "Almetyevsk"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="APP__",
        env_nested_delimiter="__",
        case_sensitive=False,
        extra="ignore",
    )

    debug: bool = False
    db: DatabaseConfig
    weather_api: WeatherAPIConfig


settings = Settings()
