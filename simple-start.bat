@echo off
echo Starting OT Performance Assurance...
echo.

echo [1/2] Installing backend dependencies...
py -3.11 -m pip install fastapi uvicorn[standard] pydantic
echo Backend ready!

echo.
echo [2/2] Starting backend server...
echo Backend will be available at http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.
py -3.11 -m uvicorn backend.app.main:app --reload --port 8000
