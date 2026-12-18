#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

export DATABASE_URL="postgresql+psycopg://better_farm:better_farm@localhost:5432/better_farm"
export OPENFGA_API_URL="http://localhost:8080"
export OPENFGA_STORE_NAME="better-farm"
export AWS_ACCESS_KEY_ID="test"
export AWS_SECRET_ACCESS_KEY="test"
export AWS_REGION="us-east-1"
export EMAIL_SENDER="smtp"
export ACTIVATION_BASE_URL="http://localhost:4200"

echo "==> dev stack"
pnpm stack:up

echo "==> migrations"
pnpm --filter @better-farm/core migrate

echo "==> openfga provisioning"
OPENFGA_STORE_ID="$(pnpm --silent --filter @better-farm/core provision:openfga | grep -oP 'OPENFGA_STORE_ID=\K.*')"
export OPENFGA_STORE_ID
echo "    OPENFGA_STORE_ID=$OPENFGA_STORE_ID"

echo "==> api + relay + consumer + frontend (Ctrl-C stops all)"
trap 'kill 0' EXIT
pnpm --filter @better-farm/core dev &
pnpm --filter @better-farm/core relay &
pnpm --filter @better-farm/core consumer &
pnpm --filter @better-farm/frontend dev &
wait
