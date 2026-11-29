#!/usr/bin/env bash
# Same as the Makefile, for machines without make.  Usage: ./run.sh setup | demo | test | skills
set -euo pipefail
cd "$(dirname "$0")"
if [ -x .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python; else PY=.venv/bin/python; fi
case "${1:-}" in
  setup) python -m venv .venv
         if [ -x .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python; else PY=.venv/bin/python; fi
         "$PY" -m pip install -q -r requirements.txt ;;
  demo) "$PY" demo.py ;;
  test) "$PY" -m pytest ;;
  skills) "$PY" skills/package.py ;;
  *) echo "Usage: ./run.sh setup | demo | test | skills"; exit 2 ;;
esac
