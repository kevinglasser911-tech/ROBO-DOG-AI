#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Install python3 first"; exit 1; }
python3 -m py_compile app.py
echo "Ready: python3 app.py (simulation only, localhost:8080)"
