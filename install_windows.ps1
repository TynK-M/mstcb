$ErrorActionPreference = "Stop"

# ==========================================
# MSTCB - Microsoft Teams Coffee Break
# Installazione Windows
# ==========================================

Set-Location $PSScriptRoot

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   MSTCB - Microsoft Teams Coffee Break" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# 1. Verifica Python
Write-Host "[1/4] Verifica installazione Python..." -ForegroundColor Yellow

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    Write-Error "Python non trovato. Installa Python 3.11 o superiore: https://www.python.org/downloads/windows/"
    exit 1
}

py -3 --version

# 2. Creazione ambiente virtuale
Write-Host ""
Write-Host "[2/4] Creazione ambiente virtuale..." -ForegroundColor Yellow

py -3 -m venv .venv

$Python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

# 3. Installazione dipendenze
Write-Host ""
Write-Host "[3/4] Installazione dipendenze Python..." -ForegroundColor Yellow

& $Python -m pip install --upgrade pip
& $Python -m pip install -r requirements.txt

# 4. Installazione Chromium per Playwright
Write-Host ""
Write-Host "[4/4] Installazione browser Chromium..." -ForegroundColor Yellow

& $Python -m playwright install chromium

# Completamento
Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host "       INSTALLAZIONE COMPLETATA!" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green

Write-Host ""
Write-Host "Per avviare MSTCB esegui:" -ForegroundColor Cyan
Write-Host ".\.venv\Scripts\python.exe -m app.main" -ForegroundColor White

Write-Host ""
