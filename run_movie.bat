@echo off
REM =====================================================
REM  AI Movie Automation - Windows launcher
REM  Sets up a Python venv, installs deps, runs pipeline
REM =====================================================
setlocal enabledelayedexpansion
cd /d "%~dp0"

set "VENV_DIR=.venv"
set "PY=python"
set "LOGDIR=Logs"
if not exist "%LOGDIR%" mkdir "%LOGDIR%"

echo ==============================================
echo  AI Movie Automation
echo ==============================================

REM --- Check Python ---
%PY% --version >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Python not found on PATH. Install Python 3.10+ from https://www.python.org/downloads/
  echo Make sure to check "Add python.exe to PATH" during install.
  pause
  exit /b 1
)

REM --- Create venv if missing ---
if not exist "%VENV_DIR%\Scripts\python.exe" (
  echo [INFO] Creating virtual environment in %VENV_DIR% ...
  %PY% -m venv "%VENV_DIR%"
  if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
  )
)

set "VPY=%VENV_DIR%\Scripts\python.exe"

REM --- Upgrade pip and install base requirements ---
echo [INFO] Installing/updating base dependencies ...
"%VPY%" -m pip install --upgrade pip >> "%LOGDIR%\pip.log" 2>&1
"%VPY%" -m pip install -r requirements.txt >> "%LOGDIR%\pip.log" 2>&1
if errorlevel 1 (
  echo [WARN] Some dependencies failed to install. See %LOGDIR%\pip.log
)

REM --- Check FFmpeg ---
ffmpeg -version >nul 2>&1
if errorlevel 1 (
  echo [WARN] FFmpeg not found on PATH. Video/audio stages will be skipped.
  echo         Download from https://www.gyan.dev/ffmpeg/builds/ and add bin to PATH.
)

REM --- Run the orchestrator (pass through any CLI args) ---
echo [INFO] Launching pipeline ...
"%VPY%" -m pipeline.orchestrator --config config.yaml %*
set "RC=%ERRORLEVEL%"

if "%RC%"=="0" (
  echo [DONE] Pipeline finished successfully.
) else (
  echo [ERROR] Pipeline exited with code %RC%. See %LOGDIR% for details.
)

pause
exit /b %RC%
