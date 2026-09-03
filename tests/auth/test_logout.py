import pytest
from playwright.sync_api import Page

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@pytest.mark.auth
class TestLogout:
    @pytest.mark.description("Logout clears the session and redirects to the login flow.")
    def test_logout_success(self, authenticated_admin: DashboardPage, login_page: LoginPage) -> None:
        authenticated_admin.logout()
        login_page.expect_auth_redirect()

    @pytest.mark.description("After logout, protected routes require authentication again.")
    def test_logout_blocks_protected_route(
        self, authenticated_user: DashboardPage, dashboard_page: DashboardPage, login_page: LoginPage
    ) -> None:
        authenticated_user.logout()
        login_page.expect_auth_redirect()
        dashboard_page.open()
        dashboard_page.expect_auth_redirect()
