import pytest

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.forbidden_page import ForbiddenPage


@pytest.mark.authorization
class TestRoleAccess:
    @pytest.mark.description("Admin role can access the admin panel.")
    def test_admin_can_access_admin_panel(self, authenticated_admin: DashboardPage, admin_page: AdminPage) -> None:
        authenticated_admin.go_to_admin()
        admin_page.expect_loaded()

    @pytest.mark.description("Standard user does not see the admin navigation link.")
    def test_user_cannot_see_admin_link(self, authenticated_user: DashboardPage) -> None:
        authenticated_user.expect_admin_link_hidden()

    @pytest.mark.description("Viewer role sees a read-only notice on the dashboard.")
    def test_viewer_sees_readonly_notice(self, authenticated_viewer: DashboardPage) -> None:
        authenticated_viewer.expect_viewer_notice()

    @pytest.mark.description("Admin role sees the admin navigation link on the dashboard.")
    def test_admin_sees_admin_link(self, authenticated_admin: DashboardPage) -> None:
        authenticated_admin.expect_admin_link_visible()
