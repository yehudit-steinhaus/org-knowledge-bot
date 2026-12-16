@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist venv (
    echo Run setup.bat first.
    pause
    exit /b 1
)
call venv\Scripts\activate.bat
echo ==== Installing the SDK. This can take a few minutes ====
pip install "openai-agents" "openai<3"
if errorlevel 1 (
    echo Installation failed. Copy the error above.
    pause
    exit /b 1
)
echo.
echo ==== Version 1: API. Please wait ====
python agent_api.py
echo.
echo ==== Version 2: SDK. Please wait ====
python agent_sdk.py
echo.
pause
