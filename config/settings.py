import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

_ROOT = Path(__file__).resolve().parent.parent
_ENV_FILE = _ROOT / "config" / "environments" / ".env"
_EXAMPLE_ENV = _ROOT / "config" / "environments" / ".env.example"

if _ENV_FILE.exists():
    load_dotenv(_ENV_FILE)
else:
    load_dotenv(_EXAMPLE_ENV)


def _env(key: str, default: str = "") -> str:
    return os.getenv(key, default)


@dataclass(frozen=True)
class Settings:
    base_url: str = _env("BASE_URL", "http://localhost:3000")
    keycloak_url: str = _env("KEYCLOAK_URL", "http://localhost:8080")
    keycloak_realm: str = _env("KEYCLOAK_REALM", "demo")
    keycloak_token_url: str = _env(
        "KEYCLOAK_TOKEN_URL",
        "http://localhost:8080/realms/demo/protocol/openid-connect/token",
    )
    keycloak_well_known_url: str = _env(
        "KEYCLOAK_WELL_KNOWN_URL",
        "http://localhost:8080/realms/demo/.well-known/openid-configuration",
    )
    oidc_client_id: str = _env("OIDC_CLIENT_ID", "demo-app")
    oidc_client_secret: str = _env("OIDC_CLIENT_SECRET", "demo-app-secret")
    admin_username: str = _env("ADMIN_USERNAME", "admin")
    admin_password: str = _env("ADMIN_PASSWORD", "Admin123!")
    user_username: str = _env("USER_USERNAME", "user")
    user_password: str = _env("USER_PASSWORD", "User123!")
    viewer_username: str = _env("VIEWER_USERNAME", "viewer")
    viewer_password: str = _env("VIEWER_PASSWORD", "Viewer123!")
    playwright_timeout: int = int(_env("PLAYWRIGHT_TIMEOUT", "10000"))
    playwright_navigation_timeout: int = int(_env("PLAYWRIGHT_NAVIGATION_TIMEOUT", "15000"))
    headless: bool = _env("HEADLESS", "true").lower() == "true"
    reports_dir: Path = _ROOT / "reports"


settings = Settings()
