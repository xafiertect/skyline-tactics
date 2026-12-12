from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Skyline Tactics API"
    app_env: str = "development"
    database_url: str = "sqlite:///../data/skyline.db"
    cors_origins: str = "http://localhost:5173"
    grid_api_key: str = ""
    llm_api_key: str = ""
    llm_model: str = "gemini-2.5-flash"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def calibration_path(self) -> Path:
        return Path(__file__).resolve().parents[3] / "data" / "calibration" / "maps.json"


settings = Settings()
