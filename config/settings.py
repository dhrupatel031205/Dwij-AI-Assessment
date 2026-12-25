import os
from pathlib import Path
from dotenv import load_dotenv

projectRoot = Path(__file__).resolve().parent.parent
load_dotenv(projectRoot / ".env")

baseUrl = os.getenv("BASE_URL", "https://www.saucedemo.com")
browser = os.getenv("BROWSER", "chromium").lower()
headless = os.getenv("HEADLESS", "true").lower() not in ("false", "0", "no")
slowMoMs = int(os.getenv("SLOW_MO_MS", "2000"))


def requiredEnv(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing {name}. Copy .env.example to .env and set the required values."
        )
    return value