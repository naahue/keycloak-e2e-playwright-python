import re

from playwright.sync_api import Locator, Page, expect

from config.settings import settings

AUTH_URL_PATTERN = re.compile(r"/login|/realms/")


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page.set_default_timeout(settings.playwright_timeout)
        self.page.set_default_navigation_timeout(settings.playwright_navigation_timeout)

    def goto(self, path: str = "") -> None:
        url = f"{settings.base_url}{path}" if path.startswith("/") else path
        self.page.goto(url)

    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def expect_visible(self, selector: str) -> None:
        expect(self.locator(selector)).to_be_visible()

    def expect_url_contains(self, fragment: str) -> None:
        expect(self.page).to_have_url(re.compile(re.escape(fragment)))

    def expect_auth_redirect(self) -> None:
        expect(self.page).to_have_url(AUTH_URL_PATTERN)
