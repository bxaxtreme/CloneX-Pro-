#!/usr/bin/env sh
set -eu
cd backend
python -m compileall -q src
pytest -q
