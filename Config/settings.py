from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    base_url: str = Field(default="https://www.apartments.com")
    browser: str = Field(default="chrome")
    headless: bool = Field(default=False)
    implicit_wait: int = Field(default=10)
    explicit_wait: int = Field(default=20)
    allure_dir: str = Field(default="reports/allure-results")

settings = Settings()