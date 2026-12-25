from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.usernameField = page.locator('[data-test="username"]')
        self.passwordField = page.locator('[data-test="password"]')
        self.loginButton = page.locator('[data-test="login-button"]')
        self.error = page.locator('[data-test="error"]')

    def open(self, baseUrl: str):
        self.page.goto(baseUrl, wait_until="domcontentloaded")
        expect(self.usernameField).to_be_visible()

    def login(self, username: str, password: str):
        self.usernameField.fill(username)
        self.passwordField.fill(password)
        self.loginButton.click()
