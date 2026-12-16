$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot
$env:HF_HOME = Join-Path $ProjectRoot ".cache\huggingface"
$env:PIP_CACHE_DIR = Join-Path $ProjectRoot ".cache\pip"

$StreamlitExe = Join-Path $ProjectRoot ".venv\Scripts\streamlit.exe"
if (-not (Test-Path $StreamlitExe)) {
    Write-Host "Creating virtual environment and installing dependencies..." -ForegroundColor Yellow
    python -m venv .venv
    & (Join-Path $ProjectRoot ".venv\Scripts\python.exe") -m pip install -r requirements.txt
}

Write-Host "Launching FarmSense AI..." -ForegroundColor Green
& $StreamlitExe run app.py
