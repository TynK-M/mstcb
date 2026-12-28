#!/usr/bin/env bash

set -Eeuo pipefail

# ==========================================
# MSTCB - Microsoft Teams Coffee Break
# Installazione Ubuntu
# ==========================================

cd "$(dirname "$0")"

# Colori terminale
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${CYAN}=========================================="
echo "   MSTCB - Microsoft Teams Coffee Break"
echo -e "==========================================${NC}"
echo ""

# Gestione errori
trap 'echo -e "\n${RED}Errore durante l’installazione. Controlla il messaggio precedente.${NC}"' ERR

# 1. Aggiornamento sistema e installazione dipendenze
echo -e "${YELLOW}[1/4] Installazione dipendenze di sistema...${NC}"

sudo apt update

sudo apt install -y \
    python3 \
    python3-venv \
    python3-pip \
    python3-pyatspi \
    gir1.2-atspi-2.0

# 2. Creazione ambiente virtuale
echo ""
echo -e "${YELLOW}[2/4] Creazione ambiente virtuale Python...${NC}"

python3 -m venv --system-site-packages .venv

source .venv/bin/activate

# 3. Installazione dipendenze Python
echo ""
echo -e "${YELLOW}[3/4] Installazione dipendenze Python...${NC}"

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# 4. Installazione Chromium per Playwright
echo ""
echo -e "${YELLOW}[4/4] Installazione browser Chromium...${NC}"

python -m playwright install chromium

# Completamento
echo ""
echo -e "${GREEN}=========================================="
echo "       INSTALLAZIONE COMPLETATA!"
echo -e "==========================================${NC}"

echo ""
echo -e "${CYAN}Per avviare MSTCB esegui:${NC}"
echo -e "${NC}source .venv/bin/activate && python -m app.main${NC}"

echo ""
