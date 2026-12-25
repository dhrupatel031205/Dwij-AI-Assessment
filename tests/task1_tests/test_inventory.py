import logging

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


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
