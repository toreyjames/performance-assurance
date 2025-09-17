@echo off
setlocal enableextensions
cd /d %~dp0\frontend
echo Installing frontend dependencies...
call npm install > nul 2>&1
echo Starting frontend server at http://localhost:5174 ...
start "Frontend Server" cmd /k "cd /d %~dp0\frontend && npm run dev"
timeout /t 3 /nobreak > nul
start "" http://localhost:5174
endlocal
