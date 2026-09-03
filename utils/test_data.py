from dataclasses import dataclass

from config.settings import settings


@dataclass(frozen=True)
class DemoUser:
    username: str
    password: str
    role: str


ADMIN_USER = DemoUser(settings.admin_username, settings.admin_password, "admin")
STANDARD_USER = DemoUser(settings.user_username, settings.user_password, "user")
VIEWER_USER = DemoUser(settings.viewer_username, settings.viewer_password, "viewer")

ALL_USERS = [ADMIN_USER, STANDARD_USER, VIEWER_USER]
