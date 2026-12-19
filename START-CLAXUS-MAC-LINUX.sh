#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -d .venv ]; then python3 -m venv .venv; fi
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python web.py &
WEB_PID=$!
cleanup(){ kill "$WEB_PID" 2>/dev/null || true; }
trap cleanup EXIT INT TERM
sleep 2
URL=http://localhost:8080
if command -v open >/dev/null 2>&1; then open "$URL"; elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$URL"; fi
printf 'CLAXUS is running at %s\nPress Ctrl+C to stop.\n' "$URL"
wait
