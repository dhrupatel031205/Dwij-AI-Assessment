from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from config.settings import (
    baseUrl,
    browser,
    headless,
    loginCases,
    requiredEnv,
    slowMoMs,
)


@pytest.fixture(scope="session", name="baseUrl")
def base_url():
    return baseUrl


@pytest.fixture
def task1Data():
    envNames = {
        "SAUCE_STANDARD_USERNAME",
        "SAUCE_PERFORMANCE_USERNAME",
        "SAUCE_PASSWORD",
        "SAUCE_INVENTORY_SORT",
        "SAUCE_CHECKOUT_PRODUCT_1",
        "SAUCE_CHECKOUT_PRODUCT_2",
        "SAUCE_CHECKOUT_FIRST_NAME",
        "SAUCE_CHECKOUT_LAST_NAME",
        "SAUCE_CHECKOUT_POSTAL_CODE",
    }
    for case in loginCases():
        envNames.add(case["username_env"])
        envNames.add(case["password_env"])

    values = {name: requiredEnv(name) for name in sorted(envNames)}
    for name in (
        "SAUCE_CHECKOUT_PRODUCT_1",
        "SAUCE_CHECKOUT_PRODUCT_2",
        "SAUCE_CHECKOUT_FIRST_NAME",
        "SAUCE_CHECKOUT_LAST_NAME",
        "SAUCE_CHECKOUT_POSTAL_CODE",
    ):
        values[name] = values[name].strip()
        if not values[name]:
            raise pytest.UsageError(f"{name} must not be empty.")

    values["SAUCE_INVENTORY_SORT"] = values["SAUCE_INVENTORY_SORT"].strip().lower()
    if values["SAUCE_INVENTORY_SORT"] not in {"az", "za", "lohi", "hilo"}:
        raise pytest.UsageError(
            "SAUCE_INVENTORY_SORT must be one of: az, za, lohi, hilo."
        )
    if (
        values["SAUCE_CHECKOUT_PRODUCT_1"].strip().casefold()
        == values["SAUCE_CHECKOUT_PRODUCT_2"].strip().casefold()
    ):
        raise pytest.UsageError(
            "SAUCE_CHECKOUT_PRODUCT_1 and SAUCE_CHECKOUT_PRODUCT_2 must be different."
        )

    return values


@pytest.fixture
def page(request, task1Data):
    with sync_playwright() as playwright:
        if browser not in ("chromium", "firefox", "webkit"):
            raise pytest.UsageError("BROWSER must be chromium, firefox, or webkit")
        browserType = getattr(playwright, browser)
        browserInstance = browserType.launch(
            headless=headless,
            slow_mo=slowMoMs if not headless else 0,
        )
        context = browserInstance.new_context(
            base_url=baseUrl,
            viewport={"width": 1280, "height": 720},
        )
        page = context.new_page()
        request.node._page = page
        yield page
        context.close()
        browserInstance.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and hasattr(item, "_page"):
        screenshotDir = Path("test-results")
        screenshotDir.mkdir(exist_ok=True)
        screenshot = screenshotDir / f"{item.name}.png"
        item._page.screenshot(path=str(screenshot), full_page=True)
