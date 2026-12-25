import logging

import pytest
from playwright.sync_api import expect

from config.settings import loginCases
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)
configuredLoginCases = loginCases()


@pytest.mark.parametrize(
    "testCase",
    configuredLoginCases,
    ids=[case["id"] for case in configuredLoginCases],
)
def test_login_data_driven(page, baseUrl, task1Data, testCase):
    username = task1Data[testCase["username_env"]]
    password = task1Data[testCase["password_env"]]
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(username, password)

    expectedResult = testCase["expected"]
    if expectedResult == "products":
        InventoryPage(page).expect_loaded()
        logger.info("Login passed for %s: product list is visible", username)
    else:
        expect(login.error).to_contain_text(expectedResult)
        logger.info("Login behaved as expected for %s: %s", username, expectedResult)
