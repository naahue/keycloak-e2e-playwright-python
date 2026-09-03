import pytest

from utils.api_client import OidcClient
from utils.test_data import ADMIN_USER


@pytest.mark.api
class TestOidcSmoke:
    @pytest.mark.description("OpenID well-known configuration endpoint is available.")
    def test_well_known_endpoint(self) -> None:
        data = OidcClient().get_well_known()
        assert data["issuer"].endswith("/realms/demo")
        assert "authorization_endpoint" in data
        assert "token_endpoint" in data

    @pytest.mark.description("Token endpoint rejects invalid credentials.")
    def test_token_invalid_credentials(self) -> None:
        response = OidcClient().request_token(ADMIN_USER.username, "invalid-password")
        assert response.status_code == 401
