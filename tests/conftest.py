from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from config.settings import baseUrl, browser, headless, requiredEnv, slowMoMs


@pytest.fixture(scope="session", name="baseUrl")
def base_url():
    return baseUrl


@pytest.fixture
def credentials():
    return {
        "SAUCE_STANDARD_USERNAME": requiredEnv("SAUCE_STANDARD_USERNAME"),
        "SAUCE_LOCKED_OUT_USERNAME": requiredEnv("SAUCE_LOCKED_OUT_USERNAME"),
        "SAUCE_PERFORMANCE_USERNAME": requiredEnv("SAUCE_PERFORMANCE_USERNAME"),
        "SAUCE_PASSWORD": requiredEnv("SAUCE_PASSWORD"),
        "SAUCE_INVALID_PASSWORD": requiredEnv("SAUCE_INVALID_PASSWORD"),
    }


@pytest.fixture
def page(request, credentials):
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
