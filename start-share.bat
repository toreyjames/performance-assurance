@echo off
setlocal enableextensions
cls
echo Building frontend for shareable deployment...
cd /d %~dp0\frontend
call npm install > nul 2>&1
call npm run build
cd /d %~dp0

echo Installing backend dependencies...
py -3.11 -m pip install fastapi pydantic sqlalchemy aiosqlite networkx python-multipart uvicorn[standard]

echo Starting single-port server at http://localhost:8000 ...
start "Share Server" cmd /k "cd /d %~dp0 && py -3.11 -m uvicorn backend.app.main:app --port 8000"
timeout /t 3 /nobreak > nul
start "" http://localhost:8000
endlocal


