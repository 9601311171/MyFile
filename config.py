import os
from dataclasses import dataclass, field


@dataclass
class Settings:
    app_name: str = "Passive Income Automation Toolkit"
    app_version: str = "1.0.0"
    database_url: str = field(
        default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./passive_income.db")
    )
    secret_key: str = field(
        default_factory=lambda: os.getenv("SECRET_KEY", "change-me-in-production")
    )
    debug: bool = field(
        default_factory=lambda: os.getenv("DEBUG", "true").lower() == "true"
    )
    openai_api_key: str = field(
        default_factory=lambda: os.getenv("OPENAI_API_KEY", "")
    )
    stripe_api_key: str = field(
        default_factory=lambda: os.getenv("STRIPE_API_KEY", "")
    )
    base_url: str = field(
        default_factory=lambda: os.getenv("BASE_URL", "http://localhost:8000")
    )


settings = Settings()
