#!/bin/bash

cd "$(dirname "$0")"

PYTHON312="/opt/homebrew/opt/python@3.12/bin/python3.12"

if [ ! -x ".venv/bin/python" ]; then
    "$PYTHON312" -m venv .venv
fi

.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python datasieve.py
