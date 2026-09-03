import pytest

from pages.admin_page import AdminPage
from pages.forbidden_page import ForbiddenPage


@pytest.mark.authorization
class TestForbidden:
    @pytest.mark.description("Standard user receives forbidden when opening admin directly.")
    def test_user_forbidden_on_admin(self, authenticated_user, admin_page: AdminPage, forbidden_page: ForbiddenPage) -> None:
        admin_page.open()
        forbidden_page.expect_loaded()

    @pytest.mark.description("Viewer role cannot access the admin panel.")
    def test_viewer_forbidden_on_admin(self, authenticated_viewer, admin_page: AdminPage, forbidden_page: ForbiddenPage) -> None:
        admin_page.open()
        forbidden_page.expect_loaded()
