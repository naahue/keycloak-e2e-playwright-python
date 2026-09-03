from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class ForbiddenPage(BasePage):
    PAGE = "[data-testid='forbidden-page']"
    MESSAGE = "[data-testid='forbidden-message']"

    def expect_loaded(self) -> None:
        expect(self.locator(self.PAGE)).to_be_visible()
        expect(self.locator(self.MESSAGE)).to_be_visible()
