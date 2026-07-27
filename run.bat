@echo off
echo ===================================================
echo   College Admission Prediction System Setup
echo ===================================================
echo.

echo [1/4] Checking for virtual environment...
IF NOT EXIST "venv" (
    echo Creating virtual environment, this may take a moment...
    python -m venv venv
)

echo.
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/4] Installing dependencies...
pip install -r requirements.txt

echo.
echo [4/4] Starting the dashboard...
echo Starting server on http://127.0.0.1:5000
echo Leave this window open to keep the server running.
echo.
python app.py

pause
