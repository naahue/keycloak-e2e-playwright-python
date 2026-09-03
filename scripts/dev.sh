#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "Starting demo stack..."
cd "$ROOT/docker"
docker compose up -d --build --wait

echo
echo "Demo ready in your browser:"
echo "  http://localhost:3000"
echo
echo "Test users:"
echo "  admin / Admin123!"
echo "  user  / User123!"
echo "  viewer / Viewer123!"
echo
echo "Run tests:  ./scripts/run-tests.sh"
echo "Stop stack: cd docker && docker compose down -v"
