import logging

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


def test_slow_user(page, baseUrl, credentials):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        credentials["SAUCE_PERFORMANCE_USERNAME"],
        credentials["SAUCE_PASSWORD"],
    )
    InventoryPage(page).expect_loaded()
    logger.info("Slow user login passed: product list loaded")
