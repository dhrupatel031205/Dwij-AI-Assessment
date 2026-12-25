import json
import os
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv

projectRoot = Path(__file__).resolve().parent.parent
load_dotenv(projectRoot / ".env")

baseUrl = os.getenv("BASE_URL", "https://www.saucedemo.com")
browser = os.getenv("BROWSER", "chromium").lower()
headless = os.getenv("HEADLESS", "true").lower() not in ("false", "0", "no")
slowMoMs = int(os.getenv("SLOW_MO_MS", "2000"))


class LoginCase(TypedDict):
    id: str
    username_env: str
    password_env: str
    expected: str


def requiredEnv(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing {name}. Copy .env.example to .env and set the required values."
        )
    return value


def loginCases() -> list[LoginCase]:
    try:
        configuredCases = json.loads(requiredEnv("SAUCE_LOGIN_CASES"))
    except json.JSONDecodeError as error:
        raise RuntimeError("SAUCE_LOGIN_CASES must contain a valid JSON list.") from error

    if not isinstance(configuredCases, list) or not configuredCases:
        raise RuntimeError("SAUCE_LOGIN_CASES must contain at least one login case.")

    cases = []
    caseIds = set()
    requiredFields = ("id", "username_env", "password_env", "expected")
    for index, configuredCase in enumerate(configuredCases, start=1):
        if not isinstance(configuredCase, dict) or any(
            not isinstance(configuredCase.get(field), str)
            or not configuredCase[field].strip()
            for field in requiredFields
        ):
            raise RuntimeError(
                "Each SAUCE_LOGIN_CASES entry must define non-empty string values for "
                f"{', '.join(requiredFields)} (entry {index})."
            )

        case: LoginCase = {
            field: configuredCase[field].strip() for field in requiredFields
        }
        if case["id"] in caseIds:
            raise RuntimeError(
                f"SAUCE_LOGIN_CASES contains duplicate id '{case['id']}'."
            )
        caseIds.add(case["id"])
        cases.append(case)

    return cases


def checkoutProducts() -> list[str]:
    try:
        configuredProducts = json.loads(requiredEnv("SAUCE_CHECKOUT_PRODUCTS"))
    except json.JSONDecodeError as error:
        raise RuntimeError(
            "SAUCE_CHECKOUT_PRODUCTS must contain a valid JSON list."
        ) from error

    if not isinstance(configuredProducts, list) or not configuredProducts:
        raise RuntimeError("SAUCE_CHECKOUT_PRODUCTS must contain at least one product.")

    products = []
    for index, product in enumerate(configuredProducts, start=1):
        if not isinstance(product, str) or not product.strip():
            raise RuntimeError(
                "Each SAUCE_CHECKOUT_PRODUCTS entry must be a non-empty product name "
                f"(entry {index})."
            )
        products.append(product.strip())

    if len({product.casefold() for product in products}) != len(products):
        raise RuntimeError("SAUCE_CHECKOUT_PRODUCTS must not contain duplicates.")

    return products