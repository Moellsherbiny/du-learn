
@echo off
title DU Learn - Development Launcher

set "ROOT_DIR=%~dp0"
set "CLIENT_DIR=%ROOT_DIR%Client"
set "SERVER_DIR=%ROOT_DIR%Server"
set "VENV_ACTIVATE=%ROOT_DIR%.venv\Scripts\activate.bat"

echo.
echo ========================================
echo          DU Learn Launcher
echo ========================================
echo.

if not exist "%CLIENT_DIR%\package.json" (
    echo [ERROR] Client package.json not found.
    pause
    exit /b 1
)

if not exist "%SERVER_DIR%\manage.py" (
    echo [ERROR] Server manage.py not found.
    pause
    exit /b 1
)

if not exist "%VENV_ACTIVATE%" (
    echo [ERROR] Root virtual environment not found.
    pause
    exit /b 1
)

where pnpm >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pnpm not found.
    pause
    exit /b 1
)

echo [1/2] Starting Backend...

start "DU Learn - Backend" cmd /k "cd /d ""%SERVER_DIR%"" && call ""%VENV_ACTIVATE%"" && python manage.py runserver"

timeout /t 2 /nobreak >nul

echo [2/2] Starting Frontend...

start "DU Learn - Frontend" cmd /k "cd /d ""%CLIENT_DIR%"" && pnpm start"

timeout /t 3 /nobreak >nul

start "" "http://localhost:3000"

echo.
echo DU Learn is starting!
pause
