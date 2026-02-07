@echo off
REM HEAVEN E-Commerce Setup Script for Windows
REM This script will set up the project and install dependencies

echo.
echo ====================================
echo   HEAVEN E-Commerce Setup
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found
echo.

REM Create virtual environment
echo [2/4] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo.
echo [3/4] Installing dependencies...
pip install -r requirements.txt

echo.
echo [4/4] Starting application...
echo.
echo ====================================
echo   HEAVEN E-Commerce Started!
echo ====================================
echo.
echo Homepage: http://localhost:5000
echo Admin: http://localhost:5000/admin-login
echo.
echo Default Credentials:
echo   Admin: admin / admin123
echo   User: testuser / test123
echo.

REM Run the application
python run.py

pause
