from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class ProfilePage(BasePage):
    PAGE = "[data-testid='profile-page']"
    EMAIL = "[data-testid='profile-email']"
    USERNAME = "[data-testid='profile-username']"

    def open(self) -> None:
        self.goto("/profile")

    def expect_loaded(self) -> None:
        expect(self.locator(self.PAGE)).to_be_visible()
        expect(self.locator(self.EMAIL)).to_be_visible()
        expect(self.locator(self.USERNAME)).to_be_visible()
