@echo off
echo ========================================
echo AI-Powered Lending Policy Assistant
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate
echo.

REM Check if .env exists
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Please create .env file with your OPENAI_API_KEY
    echo You can copy .env.example to .env and add your key
    echo.
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Checking dependencies...
pip install -q -r requirements.txt
echo.

REM Create necessary directories
if not exist "logs\" mkdir logs
if not exist "uploads\" mkdir uploads
if not exist "data\" mkdir data

REM Start the server
echo Starting server...
echo Server will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
