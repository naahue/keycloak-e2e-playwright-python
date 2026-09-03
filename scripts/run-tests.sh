#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

PYTHON="${PYTHON:-python3}"
VENV="$ROOT/.venv"
START_STACK=false

usage() {
  cat <<'EOF'
Usage: ./scripts/run-tests.sh [options] [pytest args...]

Options:
  --with-stack   Start Docker (Keycloak + demo app) before running tests
  -h, --help     Show this help

Examples:
  ./scripts/run-tests.sh
  ./scripts/run-tests.sh --with-stack
  ./scripts/run-tests.sh -m auth
  ./scripts/run-tests.sh --with-stack -m regression
EOF
}

ARGS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-stack)
      START_STACK=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      ARGS+=("$1")
      shift
      ;;
  esac
done

if [[ "$START_STACK" == true ]]; then
  echo "Starting Docker stack..."
  cd "$ROOT/docker"
  docker compose up -d --build --wait
  cd "$ROOT"
  echo
fi

if [[ ! -d "$VENV" ]]; then
  echo "Creating virtual environment at .venv ..."
  "$PYTHON" -m venv "$VENV"
fi

# shellcheck source=/dev/null
source "$VENV/bin/activate"

echo "Installing Python dependencies..."
python -m pip install -q --upgrade pip
pip install -q -r requirements.txt

echo "Installing Playwright browser (chromium)..."
playwright install chromium

echo
echo "Running tests..."
if ((${#ARGS[@]})); then
  pytest "${ARGS[@]}"
else
  pytest
fi
