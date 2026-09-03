import pytest
from playwright.sync_api import expect

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.forbidden_page import ForbiddenPage
from pages.login_page import LoginPage
from utils.test_data import ADMIN_USER, STANDARD_USER


@pytest.mark.auth
class TestLogin:
    @pytest.mark.description("Valid credentials redirect the user to the dashboard.")
    def test_login_success(self, login_page: LoginPage, dashboard_page: DashboardPage) -> None:
        login_page.login(ADMIN_USER.username, ADMIN_USER.password)
        dashboard_page.expect_loaded()

    @pytest.mark.description("Invalid credentials show an error on the Keycloak login page.")
    def test_login_invalid_credentials(self, login_page: LoginPage) -> None:
        login_page.login(ADMIN_USER.username, "wrong-password")
        login_page.expect_error_visible()

    @pytest.mark.description("Empty username and password keep the user on the login form.")
    def test_login_empty_fields(self, login_page: LoginPage) -> None:
        login_page.open_app_login()
        login_page.submit()
        login_page.expect_on_keycloak_login()
        login_page.locator(login_page.USERNAME).wait_for(state="visible")

    @pytest.mark.description("A standard user can authenticate and reach the dashboard.")
    def test_login_standard_user_success(self, login_page: LoginPage, dashboard_page: DashboardPage) -> None:
        login_page.login(STANDARD_USER.username, STANDARD_USER.password)
        dashboard_page.expect_loaded()
