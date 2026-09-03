from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class AdminPage(BasePage):
    PANEL = "[data-testid='admin-panel']"
    MESSAGE = "[data-testid='admin-message']"

    def open(self) -> None:
        self.goto("/admin")

    def expect_loaded(self) -> None:
        expect(self.locator(self.PANEL)).to_be_visible()
        expect(self.locator(self.MESSAGE)).to_be_visible()
