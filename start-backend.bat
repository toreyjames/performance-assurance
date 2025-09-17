@echo off
setlocal enableextensions
echo Installing FastAPI dependencies...
py -3.11 -m pip install fastapi pydantic sqlalchemy aiosqlite networkx python-multipart uvicorn[standard]
echo.
echo Starting backend server at http://localhost:8000 ...
start "Backend Server" cmd /k "cd /d %~dp0 && py -3.11 -m uvicorn backend.app.main:app --reload --port 8000"
timeout /t 2 /nobreak > nul
start "" http://localhost:8000
endlocal
