$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { Write-Error "Installa Python 3.11+ da https://www.python.org/downloads/windows/" }
py -3 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
& .\.venv\Scripts\python.exe -m playwright install chromium
Write-Host "MSTCB installato. Avvia con: .\.venv\Scripts\python.exe -m app.main"

