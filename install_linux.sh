#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-pyatspi gir1.2-atspi-2.0
python3 -m venv --system-site-packages .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
echo "MSTCB installato. Avvia con: source .venv/bin/activate && python -m app.main"
