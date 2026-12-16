@echo off
cd /d "%~dp0"
set "HF_HOME=%~dp0.cache\huggingface"
set "PIP_CACHE_DIR=%~dp0.cache\pip"
echo Starting FarmSense AI...
if exist ".venv\Scripts\streamlit.exe" (
    ".venv\Scripts\streamlit.exe" run app.py
) else (
    echo Virtual environment not found! Creating .venv and installing dependencies...
    python -m venv .venv
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    ".venv\Scripts\streamlit.exe" run app.py
)
pause
