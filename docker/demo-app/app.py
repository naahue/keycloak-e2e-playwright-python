import base64
import json
import os

from urllib.parse import quote

from authlib.integrations.flask_client import OAuth
from flask import Flask, redirect, render_template, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret")

oauth = OAuth(app)

_realm = os.environ.get("OIDC_REALM", "demo")
_internal_host = os.environ.get("OIDC_INTERNAL_HOST", "keycloak")
_internal_port = os.environ.get("OIDC_INTERNAL_PORT", "8080")
_public_host = os.environ.get("OIDC_PUBLIC_HOST", "localhost")
_public_port = os.environ.get("OIDC_PUBLIC_PORT", "8080")

_authorize_url = os.environ.get(
    "OIDC_AUTHORIZE_URL",
    f"http://{_public_host}:{_public_port}/realms/{_realm}/protocol/openid-connect/auth",
)
_token_url = os.environ.get(
    "OIDC_TOKEN_URL",
    f"http://{_internal_host}:{_internal_port}/realms/{_realm}/protocol/openid-connect/token",
)
_userinfo_url = os.environ.get(
    "OIDC_USERINFO_URL",
    f"http://{_internal_host}:{_internal_port}/realms/{_realm}/protocol/openid-connect/userinfo",
)
_jwks_url = os.environ.get(
    "OIDC_JWKS_URL",
    f"http://{_internal_host}:{_internal_port}/realms/{_realm}/protocol/openid-connect/certs",
)
_issuer = os.environ.get(
    "OIDC_ISSUER",
    f"http://{_public_host}:{_public_port}/realms/{_realm}",
)

oauth.register(
    name="keycloak",
    client_id=os.environ["OIDC_CLIENT_ID"],
    client_secret=os.environ["OIDC_CLIENT_SECRET"],
    authorize_url=_authorize_url,
    access_token_url=_token_url,
    userinfo_endpoint=_userinfo_url,
    jwks_uri=_jwks_url,
    issuer=_issuer,
    client_kwargs={"scope": "openid email profile"},
)


def _roles_from_token(token: dict) -> list[str]:
    userinfo = token.get("userinfo") or {}
    realm_access = userinfo.get("realm_access")
    if isinstance(realm_access, dict):
        return realm_access.get("roles", [])

    access_token = token.get("access_token", "")
    if not access_token or access_token.count(".") < 2:
        return []

    payload = access_token.split(".")[1]
    payload += "=" * (-len(payload) % 4)
    claims = json.loads(base64.urlsafe_b64decode(payload))
    realm_access = claims.get("realm_access", {})
    if isinstance(realm_access, dict):
        return realm_access.get("roles", [])
    return []


def current_roles():
    return session.get("roles", [])


def has_role(role: str) -> bool:
    return role in current_roles()


@app.route("/")
def index():
    if "user" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("dashboard"))


@app.route("/login")
def login():
    redirect_uri = os.environ.get("OIDC_REDIRECT_URI", url_for("callback", _external=True))
    return oauth.keycloak.authorize_redirect(redirect_uri=redirect_uri)


@app.route("/callback")
def callback():
    token = oauth.keycloak.authorize_access_token()
    userinfo = token.get("userinfo") or {}
    session["user"] = userinfo
    session["roles"] = _roles_from_token(token)
    session["id_token"] = token.get("id_token")
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template(
        "dashboard.html",
        user=session["user"],
        roles=current_roles(),
        is_admin=has_role("admin"),
        is_viewer=has_role("viewer"),
    )


@app.route("/admin")
def admin():
    if "user" not in session:
        return redirect(url_for("login"))
    if not has_role("admin"):
        return render_template("forbidden.html"), 403
    return render_template("admin.html", user=session["user"])


@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("profile.html", user=session["user"], roles=current_roles())


@app.route("/logout")
def logout():
    id_token = session.get("id_token")
    session.clear()
    post_logout = os.environ.get(
        "OIDC_POST_LOGOUT_REDIRECT_URI",
        f"http://{_public_host}:3000/login",
    )
    query = (
        f"client_id={os.environ['OIDC_CLIENT_ID']}"
        f"&post_logout_redirect_uri={quote(post_logout, safe='')}"
    )
    if id_token:
        query += f"&id_token_hint={quote(id_token, safe='')}"
    end_session = (
        f"http://{_public_host}:{_public_port}/realms/{_realm}/protocol/openid-connect/logout?{query}"
    )
    return redirect(end_session)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=False)
