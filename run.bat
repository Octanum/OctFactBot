@echo off
title OctFactBot

cd /d "%~dp0"

:: Check if .venv exists, create if not
if not exist ".venv\Scripts\python.exe" (
    echo [OctFactBot] Creating Python virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment. Make sure Python is installed.
        pause
        exit /b 1
    )
)

:: Activate venv and install dependencies
echo [OctFactBot] Installing dependencies...
.venv\Scripts\pip install -r backend\requirements.txt -q
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

:: Check if .env exists, copy from example if not
if not exist ".env" (
    echo [OctFactBot] Creating .env from .env.example...
    copy .env.example .env > nul
    echo [WARNING] Edit .env and set your AI_API_KEY before using the chat.
)

:: Start the server using uvicorn (properly resolves backend package)
echo [OctFactBot] Starting server...
echo [OctFactBot] Open http://localhost:8000 in your browser.
echo.
.venv\Scripts\python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000

pause
