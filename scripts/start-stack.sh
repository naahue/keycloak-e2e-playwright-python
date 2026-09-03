#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../docker"
docker compose up -d --build --wait
echo "Stack ready:"
echo "  Demo app:  http://localhost:3000"
echo "  Keycloak:  http://localhost:8080"
