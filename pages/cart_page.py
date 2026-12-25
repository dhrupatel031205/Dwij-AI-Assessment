from playwright.sync_api import Page, expect


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkoutButton = page.locator('[data-test="checkout"]')
        self.firstName = page.locator('[data-test="firstName"]')
        self.lastName = page.locator('[data-test="lastName"]')
        self.postcode = page.locator('[data-test="postalCode"]')
        self.continueButton = page.locator('[data-test="continue"]')
        self.finishButton = page.locator('[data-test="finish"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')

    def open(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()
        expect(self.page.locator(".title")).to_have_text("Your Cart")

    def start_checkout(self):
        self.checkoutButton.click()
        expect(self.firstName).to_be_visible()

    def enter_details(self, firstName="Test", lastName="User", postcode="12345"):
        self.firstName.fill(firstName)
        self.lastName.fill(lastName)
        self.postcode.fill(postcode)
        self.continueButton.click()
        expect(self.page.locator(".title")).to_have_text("Checkout: Overview")

    def text_amount(self, locator) -> float:
        text = locator.inner_text()
        return float(text.rsplit("$", 1)[1].strip())

    def finish_order(self):
        self.finishButton.click()
        expect(self.page.locator('[data-test="complete-header"]')).to_have_text(
            "Thank you for your order!"
        )
