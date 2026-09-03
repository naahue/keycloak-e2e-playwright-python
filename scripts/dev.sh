#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "Starting demo stack..."
"$ROOT/scripts/start-stack.sh"

echo
echo "Demo ready in your browser:"
echo "  http://localhost:3000"
echo
echo "Test users:"
echo "  admin / Admin123!"
echo "  user  / User123!"
echo "  viewer / Viewer123!"
echo
echo "To run tests: ./scripts/run-tests.sh"
echo "To stop stack: cd docker && docker compose down -v"
