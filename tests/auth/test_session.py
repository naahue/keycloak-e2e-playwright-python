import pytest

from pages.dashboard_page import DashboardPage


@pytest.mark.auth
class TestSession:
    @pytest.mark.description("An authenticated session persists after page refresh.")
    def test_session_persists_after_refresh(self, authenticated_user: DashboardPage, page) -> None:
        page.reload()
        authenticated_user.expect_loaded()

    @pytest.mark.description("Unauthenticated access to dashboard redirects to login.")
    def test_unauthenticated_redirects_to_login(self, dashboard_page: DashboardPage) -> None:
        dashboard_page.open()
        dashboard_page.expect_auth_redirect()

    @pytest.mark.description("Direct access to admin without login redirects to authentication.")
    def test_admin_requires_authentication(self, admin_page) -> None:
        admin_page.open()
        admin_page.expect_auth_redirect()
