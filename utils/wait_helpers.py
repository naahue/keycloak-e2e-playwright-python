import time

import httpx

from config.settings import settings


def wait_for_url(url: str, timeout: int = 120, interval: float = 2.0) -> None:
    deadline = time.time() + timeout
    last_error = None
    while time.time() < deadline:
        try:
            response = httpx.get(url, timeout=5.0, follow_redirects=True)
            if response.status_code < 500:
                return
        except httpx.HTTPError as exc:
            last_error = exc
        time.sleep(interval)
    raise TimeoutError(f"Service not ready at {url}: {last_error}")


def wait_for_services() -> None:
    wait_for_url(f"{settings.keycloak_url}/realms/{settings.keycloak_realm}")
    wait_for_url(f"{settings.base_url}/login")
