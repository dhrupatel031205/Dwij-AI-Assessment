import logging

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


def test_sorting_by_configured_option(page, baseUrl, task1Data):
    login = LoginPage(page)
    login.open(baseUrl)
    login.login(
        task1Data["SAUCE_STANDARD_USERNAME"],
        task1Data["SAUCE_PASSWORD"],
    )

    inventory = InventoryPage(page)
    inventory.expect_loaded()
    sortOption = task1Data["SAUCE_INVENTORY_SORT"]
    inventory.sort_by(sortOption)
    products = inventory.product_prices()

    if sortOption in {"az", "za"}:
        sortedValues = [name.casefold() for name, _ in products]
    else:
        sortedValues = [price for _, price in products]
    reverseOrder = sortOption in {"za", "hilo"}
    assert sortedValues == sorted(sortedValues, reverse=reverseOrder), (
        f"Inventory is not sorted for option {sortOption!r}: {sortedValues}"
    )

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
    logger.info(
        "Inventory sorted by option %s:\n%s", sortOption, "\n".join(report)
    )
