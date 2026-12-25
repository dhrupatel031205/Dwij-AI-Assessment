import logging

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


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
