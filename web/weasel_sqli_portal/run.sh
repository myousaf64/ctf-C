#!/usr/bin/env bash
set -euo pipefail
IMAGE=weasel_sqli_portal:latest
PORT="${1:-${PORT:-5002}}"
docker build -t "$IMAGE" .
docker run --rm -p "${PORT}:5002" "$IMAGE"
