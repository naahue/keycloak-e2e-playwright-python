from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = "#username"
    PASSWORD = "#password"
    SUBMIT = "#kc-login"
    ERROR = "#input-error, .kc-feedback-text, [data-testid='login-error']"

    def open_app_login(self) -> None:
        self.goto("/login")

    def fill_credentials(self, username: str, password: str) -> None:
        self.locator(self.USERNAME).fill(username)
        self.locator(self.PASSWORD).fill(password)

    def submit(self) -> None:
        self.locator(self.SUBMIT).click()

    def login(self, username: str, password: str) -> None:
        self.open_app_login()
        self.fill_credentials(username, password)
        self.submit()

    def expect_error_visible(self) -> None:
        expect(self.locator(self.ERROR).first).to_be_visible()

    def expect_on_keycloak_login(self) -> None:
        self.expect_auth_redirect()
        self.locator(self.USERNAME).wait_for(state="visible")
