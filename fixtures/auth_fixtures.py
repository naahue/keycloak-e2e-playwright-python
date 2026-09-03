import pytest
from playwright.sync_api import Page

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.forbidden_page import ForbiddenPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from utils.test_data import ADMIN_USER, STANDARD_USER, VIEWER_USER, DemoUser


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def admin_page(page: Page) -> AdminPage:
    return AdminPage(page)


@pytest.fixture
def profile_page(page: Page) -> ProfilePage:
    return ProfilePage(page)


@pytest.fixture
def forbidden_page(page: Page) -> ForbiddenPage:
    return ForbiddenPage(page)


def _login_as(page: Page, user: DemoUser) -> DashboardPage:
    login = LoginPage(page)
    login.login(user.username, user.password)
    dashboard = DashboardPage(page)
    dashboard.expect_loaded()
    return dashboard


@pytest.fixture
def authenticated_admin(page: Page) -> DashboardPage:
    return _login_as(page, ADMIN_USER)


@pytest.fixture
def authenticated_user(page: Page) -> DashboardPage:
    return _login_as(page, STANDARD_USER)


@pytest.fixture
def authenticated_viewer(page: Page) -> DashboardPage:
    return _login_as(page, VIEWER_USER)
