from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class DashboardPage(BasePage):
    DASHBOARD = "[data-testid='dashboard']"
    WELCOME = "[data-testid='welcome-message']"
    ROLES = "[data-testid='user-roles']"
    NAV_ADMIN = "[data-testid='nav-admin']"
    NAV_PROFILE = "[data-testid='nav-profile']"
    NAV_LOGOUT = "[data-testid='nav-logout']"
    VIEWER_NOTICE = "[data-testid='viewer-notice']"

    def open(self) -> None:
        self.goto("/dashboard")

    def expect_loaded(self) -> None:
        expect(self.locator(self.DASHBOARD)).to_be_visible()
        expect(self.locator(self.WELCOME)).to_be_visible()

    def expect_admin_link_visible(self) -> None:
        expect(self.locator(self.NAV_ADMIN)).to_be_visible()

    def expect_admin_link_hidden(self) -> None:
        expect(self.locator(self.NAV_ADMIN)).to_have_count(0)

    def go_to_admin(self) -> None:
        self.locator(self.NAV_ADMIN).click()

    def go_to_profile(self) -> None:
        self.locator(self.NAV_PROFILE).click()

    def logout(self) -> None:
        self.locator(self.NAV_LOGOUT).click()

    def expect_viewer_notice(self) -> None:
        expect(self.locator(self.VIEWER_NOTICE)).to_be_visible()
