import httpx

from config.settings import settings


class OidcClient:
    def get_well_known(self) -> dict:
        response = httpx.get(settings.keycloak_well_known_url, timeout=10.0)
        response.raise_for_status()
        return response.json()

    def request_token(self, username: str, password: str) -> httpx.Response:
        return httpx.post(
            settings.keycloak_token_url,
            data={
                "grant_type": "password",
                "client_id": settings.oidc_client_id,
                "client_secret": settings.oidc_client_secret,
                "username": username,
                "password": password,
            },
            timeout=10.0,
        )
