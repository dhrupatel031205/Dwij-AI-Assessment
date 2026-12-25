import logging

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


@pytest.mark.parametrize(
    ("usernameEnv", "passwordEnv", "expectedResult"),
    [
        ("SAUCE_STANDARD_USERNAME", "SAUCE_PASSWORD", "products"),
        (
            "SAUCE_LOCKED_OUT_USERNAME",
            "SAUCE_PASSWORD",
            "Sorry, this user has been locked out.",
        ),
        (
            "SAUCE_STANDARD_USERNAME",
            "SAUCE_INVALID_PASSWORD",
            "Username and password do not match",
        ),
    ],
    ids=["standard-user", "locked-out-user", "wrong-password"],
)
def test_login_data_driven(
    page,
    baseUrl,
    credentials,
    usernameEnv,
    passwordEnv,
    expectedResult,
):
    username = credentials[usernameEnv]
    password = credentials[passwordEnv]
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(username, password)

    if expectedResult == "products":
        InventoryPage(page).expect_loaded()
        logger.info("Login passed for %s: product list is visible", username)
    else:
        expect(login.error).to_contain_text(expectedResult)
        logger.info("Login behaved as expected for %s: %s", username, expectedResult)
