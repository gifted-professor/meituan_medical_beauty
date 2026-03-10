@echo off
setlocal enableextensions
chcp 65001 > nul
cd /d "%~dp0"

set "INIT_FLAG=.startup_initialized"
set "NEED_INIT=0"
set "PY_CMD="

if /i "%~1"=="--init" set "NEED_INIT=1"
if /i "%~1"=="-i" set "NEED_INIT=1"

if not exist "%INIT_FLAG%" set "NEED_INIT=1"

where python >nul 2>nul
if not errorlevel 1 set "PY_CMD=python"

if not defined PY_CMD (
    where py >nul 2>nul
    if not errorlevel 1 set "PY_CMD=py"
)

if not defined PY_CMD (
    echo Python not found. Please install Python or add it to PATH.
    pause
    exit /b 1
)

if "%NEED_INIT%"=="1" (
    echo === First-time setup: install dependencies ===
    %PY_CMD% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo Dependency install failed. Continue to try starting project...
    )

    echo === First-time setup: initialize database ===
    %PY_CMD% init_db.py
    if errorlevel 1 (
        echo Database init failed. Continue to try starting project...
    ) else (
        > "%INIT_FLAG%" echo initialized at %date% %time%
        echo === Setup completed ===
    )
) else (
    echo === Setup already done, skip install/init ===
    echo === Tip: run "%~nx0 --init" to force re-init ===
)

echo === Start project ===
start "" http://localhost:5001
%PY_CMD% app.py

pause
exit /b 0
