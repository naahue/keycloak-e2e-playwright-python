import pytest
from playwright.sync_api import Page

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.test_data import ADMIN_USER, STANDARD_USER


@pytest.mark.regression
class TestCriticalFlows:
    @pytest.mark.description("Regression: login, visit profile, and logout complete successfully.")
    def test_login_navigate_logout_flow(self, login_page: LoginPage, dashboard_page: DashboardPage, profile_page) -> None:
        login_page.login(STANDARD_USER.username, STANDARD_USER.password)
        dashboard_page.expect_loaded()
        dashboard_page.go_to_profile()
        profile_page.expect_loaded()
        dashboard_page.logout()

    @pytest.mark.description("Regression: admin login, admin panel access, and logout.")
    def test_admin_full_flow(self, login_page: LoginPage, dashboard_page: DashboardPage, admin_page: AdminPage) -> None:
        login_page.login(ADMIN_USER.username, ADMIN_USER.password)
        dashboard_page.expect_loaded()
        dashboard_page.go_to_admin()
        admin_page.expect_loaded()
        dashboard_page.logout()

    @pytest.mark.description("Regression: repeated invalid login attempts keep the user unauthenticated.")
    def test_repeated_invalid_login(self, login_page: LoginPage, page: Page) -> None:
        for _ in range(3):
            login_page.open_app_login()
            login_page.fill_credentials(STANDARD_USER.username, "bad-password")
            login_page.submit()
            login_page.expect_error_visible()
        page.goto("/dashboard")
        login_page = LoginPage(page)
        login_page.expect_auth_redirect()
