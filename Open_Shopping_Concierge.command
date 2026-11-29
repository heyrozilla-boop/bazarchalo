#!/bin/bash
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

if ! lsof -i :8787 >/dev/null 2>&1; then
  echo "Starting Shopping Concierge server on http://127.0.0.1:8787/ ..."
  nohup python3 backend/server.py --host 127.0.0.1 --port 8787 >/tmp/shopping_concierge.log 2>&1 &
  sleep 1
fi

open "http://127.0.0.1:8787/"
echo "Shopping Concierge opened in your browser at http://127.0.0.1:8787/"
