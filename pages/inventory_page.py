from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.sortSelect = page.locator('[data-test="product-sort-container"]')
        self.prices = page.locator('[data-test="inventory-item-price"]')
        self.cartBadge = page.locator('[data-test="shopping-cart-badge"]')

    def expect_loaded(self):
        expect(
            self.page.locator('[data-test="inventory-item"]').first
        ).to_be_visible(timeout=15000)

    def sort_by(self, option: str):
        self.sortSelect.select_option(option)
        expect(self.prices.first).to_be_visible()

    def prices_as_numbers(self):
        return [float(text.replace("$", "").strip()) for text in self.prices.all_text_contents()]

    def product_prices(self) -> list[tuple[str, float]]:
        items = self.page.locator('[data-test="inventory-item"]')
        return [
            (
                items.nth(index)
                .locator('[data-test="inventory-item-name"]')
                .inner_text()
                .strip(),
                float(
                    items.nth(index)
                    .locator('[data-test="inventory-item-price"]')
                    .inner_text()
                    .replace("$", "")
                    .strip()
                ),
            )
            for index in range(items.count())
        ]

    def add_to_cart(self, productName: str):
        item = self.page.locator('[data-test="inventory-item"]').filter(
            has_text=productName
        )
        item.locator("button").click()

    def price_for(self, productName: str) -> float:
        item = self.page.locator('[data-test="inventory-item"]').filter(
            has_text=productName
        )
        text = item.locator('[data-test="inventory-item-price"]').inner_text()
        return float(text.replace("$", "").strip())

    def expect_cart_count(self, count: int):
        expect(self.cartBadge).to_have_text(str(count))
