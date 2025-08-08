from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    NEWS_API_KEY: str 
    DATABASE_URL: str

    model_config = SettingsConfigDict(
                        env_file=".env",
                        extra="ignore",
                    )

Config = Settings()
