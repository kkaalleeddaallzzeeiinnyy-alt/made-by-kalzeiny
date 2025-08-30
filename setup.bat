@echo off
title Inventory Management System - Setup
color 0A

echo.
echo ========================================
echo   Inventory Management System Setup
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo Please install Python 3.7+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found

echo.
echo [2/4] Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install packages
    echo.
    echo Please check your internet connection and try again
    echo You can also try: pip install --upgrade pip
    echo.
    pause
    exit /b 1
)
echo ✅ Packages installed successfully

echo.
echo [3/4] Initializing database...
python -c "from app import init_db; init_db(); print('Database initialized')"
if %errorlevel% neq 0 (
    echo ❌ Failed to initialize database
    pause
    exit /b 1
)
echo ✅ Database initialized

echo.
echo [4/4] Adding demo data...
python demo_data.py
if %errorlevel% neq 0 (
    echo ⚠️  Demo data not added (database may already have data)
) else (
    echo ✅ Demo data added
)

echo.
echo ========================================
echo   Setup Complete! 🎉
echo ========================================
echo.
echo Your Inventory Management System is ready!
echo.
echo To start the application:
echo   1. Double-click 'start.bat' 
echo   2. Or run: python app.py
echo   3. Or run: python run.py
echo.
echo Access the application at: http://localhost:5000
echo Login with: admin / admin
echo.
echo Files created:
echo   • inventory.db (database)
echo   • All application files
echo.
echo Press any key to exit...
pause >nul
