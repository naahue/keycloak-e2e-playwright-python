import pytest

from pages.dashboard_page import DashboardPage
from pages.profile_page import ProfilePage


@pytest.mark.navigation
class TestUiElements:
    @pytest.mark.description("Dashboard displays welcome message and role information.")
    def test_dashboard_elements_visible(self, authenticated_user: DashboardPage) -> None:
        authenticated_user.expect_loaded()

    @pytest.mark.description("User can navigate from dashboard to profile page.")
    def test_navigate_to_profile(self, authenticated_user: DashboardPage, profile_page: ProfilePage) -> None:
        authenticated_user.go_to_profile()
        profile_page.expect_loaded()
