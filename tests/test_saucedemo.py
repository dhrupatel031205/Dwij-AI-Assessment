import logging

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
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


def test_sorting_low_to_high(page, baseUrl, credentials):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        credentials["SAUCE_STANDARD_USERNAME"],
        credentials["SAUCE_PASSWORD"],
    )

    inventory = InventoryPage(page)
    inventory.expect_loaded()
    inventory.sort_low_to_high()
    products = inventory.product_prices()
    prices = [price for _, price in products]

    assert prices == sorted(prices), f"Prices are not in ascending order: {prices}"
    productWidth = max(len("Product"), *(len(name) for name, _ in products))
    priceWidth = max(len("Price"), *(len(f"${price:.2f}") for _, price in products))
    report = [
        f"  {'Product':<{productWidth}}  {'Price':>{priceWidth}}",
        "  " + "-" * (productWidth + priceWidth + 2),
        *(
            f"  {name:<{productWidth}}  {'$' + format(price, '.2f'):>{priceWidth}}"
            for name, price in products
        ),
    ]
    logger.info("Inventory sorted low to high:\n%s", "\n".join(report))


def test_checkout_totals(page, baseUrl, credentials):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        credentials["SAUCE_STANDARD_USERNAME"],
        credentials["SAUCE_PASSWORD"],
    )

    inventory = InventoryPage(page)
    inventory.expect_loaded()
    backpackPrice = inventory.price_for("Sauce Labs Backpack")
    bikeLightPrice = inventory.price_for("Sauce Labs Bike Light")
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.expect_cart_count(2)

    cart = CartPage(page)
    cart.open()
    cart.start_checkout()
    cart.enter_details()

    itemTotal = cart.text_amount(cart.subtotal)
    tax = cart.text_amount(cart.tax)
    finalTotal = cart.text_amount(cart.total)
    expectedItemTotal = round(backpackPrice + bikeLightPrice, 2)

    assert itemTotal == expectedItemTotal, (
        f"Item total should be {expectedItemTotal}, but got {itemTotal}"
    )
    assert finalTotal == round(itemTotal + tax, 2), (
        f"Final total should equal item total plus tax: "
        f"{itemTotal} + {tax} = {finalTotal}"
    )
    logger.info(
        "Checkout totals passed: items $%.2f + tax $%.2f = total $%.2f",
        itemTotal,
        tax,
        finalTotal,
    )
    cart.finish_order()
    logger.info("Checkout completed: confirmation message is visible")


def test_slow_user(page, baseUrl, credentials):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        credentials["SAUCE_PERFORMANCE_USERNAME"],
        credentials["SAUCE_PASSWORD"],
    )
    InventoryPage(page).expect_loaded()
    logger.info("Slow user login passed: product list loaded")
