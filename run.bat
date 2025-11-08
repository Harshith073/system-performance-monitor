@echo off
REM System Performance Monitor - Windows Startup Script

echo ==================================
echo System Performance Monitor
echo ==================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
    echo Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import psutil" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo Dependencies installed
) else (
    echo Dependencies already installed
)

REM Create necessary directories
if not exist "logs\" mkdir logs
if not exist "exports\" mkdir exports

echo.
echo Starting System Performance Monitor...
echo Access the dashboard at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the application
python app.py
