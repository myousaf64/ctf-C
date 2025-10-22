#!/usr/bin/env bash
set -euo pipefail

IMAGE=weasel_header_ctf:latest
PORT="${1:-${PORT:-5001}}"
NAME="weasel_header_ctf_${PORT}"

docker build -t "$IMAGE" .
docker run --rm -p "${PORT}:5001" --name "$NAME" "$IMAGE"
