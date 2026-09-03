# QA Automation — Playwright + Python

Public end-to-end test automation framework for a fictional OIDC application (**AccessHub Demo**) backed by **Keycloak**. Built to demonstrate professional QA Automation practices: Page Object Model, pytest fixtures, role-based access testing, OIDC smoke checks, and CI/CD with GitHub Actions.

> **Note:** This is an independent portfolio project. It does not contain proprietary code, credentials, or configurations from any employer or client.

## Project overview

This project automates authentication, authorization, session, navigation, and regression scenarios against a self-contained demo stack. It shows how I approach:

- E2E test design with **Playwright** and **Python**
- Maintainable structure with **Page Objects** and reusable fixtures
- **IAM/OIDC** concepts (login flows, roles, sessions, token endpoint)
- Evidence on failure (screenshots, traces, HTML report)
- Reproducible environments with **Docker**

## Tech stack

| Tool | Purpose |
|------|---------|
| Python 3.12 | Test runtime |
| Playwright | Browser automation |
| Pytest | Test runner, markers, fixtures |
| Keycloak | Identity provider (OIDC) |
| Flask + Authlib | Demo application |
| Docker Compose | Local/CI environment |
| GitHub Actions | Continuous integration |
| httpx | OIDC API smoke tests |
| pytest-html | HTML test report |

## Architecture

```
qa-automation-playwright-python/
├── config/              # Environment settings (.env)
├── docker/              # Keycloak + demo app (docker compose)
├── pages/               # Page Object Model
├── fixtures/            # Auth fixtures (authenticated sessions)
├── utils/               # API client, test data, wait helpers
├── tests/
│   ├── auth/            # Login, logout, session
│   ├── authorization/   # Roles and forbidden access
│   ├── navigation/      # UI elements and navigation
│   ├── regression/      # Critical end-to-end flows
│   └── api/             # OIDC smoke tests
├── reports/             # Screenshots, traces, HTML report (gitignored)
├── scripts/             # dev.sh, run-tests.sh
└── .github/workflows/   # CI pipeline
```

### Responsibilities

| Layer | Responsibility |
|-------|----------------|
| `pages/` | UI interactions and assertions per screen |
| `fixtures/` | Reusable authenticated browser sessions |
| `utils/` | Test data, OIDC client, service health checks |
| `config/` | URLs, credentials, timeouts from environment |
| `tests/` | Thin test cases that orchestrate page objects |
| `docker/` | Runnable SUT (System Under Test) |

## Test scenarios (22 tests)

| Suite | Scenarios |
|-------|-----------|
| **auth** | Login success, invalid credentials, empty fields, standard user login |
| **auth** | Logout, protected route after logout |
| **auth** | Session persistence, unauthenticated redirect, admin requires auth |
| **authorization** | Admin access, user without admin link, viewer read-only, admin nav visible |
| **authorization** | Forbidden for user/viewer on admin panel |
| **navigation** | Dashboard elements, profile navigation |
| **regression** | Login → profile → logout, admin full flow, repeated invalid login |
| **api** | OpenID well-known endpoint, invalid token request |

### Demo users (fictional)

| Username | Password | Roles |
|----------|----------|-------|
| `admin` | `Admin123!` | admin, user |
| `user` | `User123!` | user |
| `viewer` | `Viewer123!` | viewer |

## How to run

### Prerequisites

- Docker & Docker Compose
- Python 3.12+
- Git

### Quick start (recommended)

**View the demo in your browser:**

```bash
chmod +x scripts/*.sh
./scripts/dev.sh
```

Open http://localhost:3000

**Run tests (setup + pytest in one command):**

```bash
./scripts/run-tests.sh --with-stack
```

This automatically: creates the venv, runs `pip install`, installs Playwright Chromium, starts Docker, and runs `pytest`.

Tests only (when Docker is already running):

```bash
./scripts/run-tests.sh
```

Useful options:

```bash
./scripts/run-tests.sh -m auth
./scripts/run-tests.sh --with-stack -m regression
HEADLESS=false ./scripts/run-tests.sh -m auth
```

### Manual setup (optional)

<details>
<summary>Step-by-step commands</summary>

```bash
cd docker && docker compose up -d --build --wait
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest
```

</details>

### Stop the stack

```bash
cd docker && docker compose down -v
```

## CI/CD

GitHub Actions workflow (`.github/workflows/ci.yml`):

```
Push / Pull Request
        ↓
Install Python + dependencies
        ↓
Install Playwright browsers
        ↓
docker compose up (Keycloak + demo app)
        ↓
pytest
        ↓
Upload artifacts on failure (screenshots, traces, report)
```

## Test evidence

| Artifact | When | Location |
|----------|------|----------|
| Screenshots | Test failure (pytest-playwright) | `reports/traces/` |
| Playwright traces | Test failure | `reports/traces/` |
| HTML report | Every run | `reports/report.html` |
| Custom screenshots | Test failure (conftest hook) | `reports/*.png` |

## Key practices demonstrated

- **Page Object Model** — UI logic isolated from test cases
- **Thin tests** — tests orchestrate; pages assert
- **Stable selectors** — `data-testid` on demo app; Keycloak standard IDs
- **Fixtures** — `authenticated_admin`, `authenticated_user`, `authenticated_viewer`
- **Markers** — `auth`, `authorization`, `regression`, `api`
- **Environment separation** — `.env.example` + config module
- **Health checks** — wait for Keycloak and demo app before tests
- **API + UI** — OIDC well-known and token endpoint smoke tests
- **Evidence on failure** — screenshots and traces for debugging
- **Dockerized SUT** — same stack locally and in CI

## What this project represents

This portfolio project reflects how I work as a **QA Automation Engineer** with experience in **IAM, Keycloak, and OIDC** — using professional patterns (layered structure, fixtures, CI, evidence) in a clean, public, independent codebase.

## License

MIT — feel free to use as a reference for learning purposes.
