@echo off
setlocal EnableExtensions

set "SCRIPT_DIR=%~dp0"
for %%I in ("%SCRIPT_DIR%..") do set "PROJECT_ROOT=%%~fI"
cd /d "%PROJECT_ROOT%"
echo ==========================================
echo Python Beginner Playground Setup (Windows)
echo ==========================================
echo.

set "PYTHON_CMD="
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 set "PYTHON_CMD=py -3"

if not defined PYTHON_CMD (
    where python >nul 2>nul
    if %ERRORLEVEL% EQU 0 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    echo [ERROR] Python 3 was not found.
    echo Please install Python 3 from https://www.python.org/downloads/
    echo and check the option: "Add python.exe to PATH".
    echo.
    pause
    exit /b 1
)

echo [INFO] Using Python command: %PYTHON_CMD%
%PYTHON_CMD% --version
if %ERRORLEVEL% NEQ 0 goto :error

if not exist ".venv\" (
    echo [INFO] Creating virtual environment in .venv ...
    %PYTHON_CMD% -m venv .venv
    if %ERRORLEVEL% NEQ 0 goto :error
) else (
    echo [INFO] Found existing .venv folder. Reusing it.
)

echo [INFO] Activating .venv ...
call .venv\Scripts\activate.bat
if %ERRORLEVEL% NEQ 0 goto :error

echo [INFO] Upgrading pip ...
python -m pip install --upgrade pip
if %ERRORLEVEL% NEQ 0 goto :error

if exist "requirements.txt" (
    echo [INFO] Installing dependencies from requirements.txt ...
    pip install -r requirements.txt
    if %ERRORLEVEL% NEQ 0 goto :error
) else (
    echo [WARN] requirements.txt not found. Skipping dependency install.
)

echo.
echo [SUCCESS] Environment is ready.
echo Next step:
echo   python exercises\cw1\01_tax_income\starter.py
echo.
pause
exit /b 0

:error
echo.
echo [ERROR] Setup failed.
echo Please copy the messages above and ask for help.
echo.
pause
exit /b 1
