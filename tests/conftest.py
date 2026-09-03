import pytest
from playwright.sync_api import Page

from config.settings import settings
from utils.wait_helpers import wait_for_services

pytest_plugins = ["fixtures.auth_fixtures"]


@pytest.fixture(scope="session", autouse=True)
def wait_for_stack() -> None:
    wait_for_services()


@pytest.fixture(scope="session")
def browser_type_launch_args() -> dict:
    return {"headless": settings.headless}


@pytest.fixture(scope="session")
def base_url() -> str:
    return settings.base_url


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def capture_artifacts_on_failure(page: Page, request) -> None:
    yield
    failed = getattr(request.node, "rep_call", None)
    if failed is None or not failed.failed:
        return
    settings.reports_dir.mkdir(parents=True, exist_ok=True)
    slug = request.node.nodeid.replace("/", "_").replace("::", "_")
    screenshot_path = settings.reports_dir / f"{slug}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
