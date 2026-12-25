import logging

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


def test_checkout_totals(page, baseUrl, task1Data):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        task1Data["SAUCE_STANDARD_USERNAME"],
        task1Data["SAUCE_PASSWORD"],
    )

    inventory = InventoryPage(page)
    inventory.expect_loaded()
    products = task1Data["SAUCE_CHECKOUT_PRODUCTS"]
    productPrices = [inventory.price_for(product) for product in products]
    for product in products:
        inventory.add_to_cart(product)
    inventory.expect_cart_count(len(products))

    cart = CartPage(page)
    cart.open()
    cart.start_checkout()
    cart.enter_details(
        firstName=task1Data["SAUCE_CHECKOUT_FIRST_NAME"],
        lastName=task1Data["SAUCE_CHECKOUT_LAST_NAME"],
        postcode=task1Data["SAUCE_CHECKOUT_POSTAL_CODE"],
    )

    itemTotal = cart.text_amount(cart.subtotal)
    tax = cart.text_amount(cart.tax)
    finalTotal = cart.text_amount(cart.total)
    expectedItemTotal = round(sum(productPrices), 2)

    assert itemTotal == expectedItemTotal, (
        f"Item total should be {expectedItemTotal}, but got {itemTotal}"
    )
    assert finalTotal == round(itemTotal + tax, 2), (
        f"Final total should equal item total plus tax: "
        f"{itemTotal} + {tax} = {finalTotal}"
    )
    logger.info(
        "Checkout totals passed for %d products: items $%.2f + tax $%.2f = total $%.2f",
        len(products),
        itemTotal,
        tax,
        finalTotal,
    )
    cart.finish_order()
    logger.info("Checkout completed: confirmation message is visible")
