@echo off
setlocal enableextensions
cls

rem Fancy console headings using PowerShell colors
powershell -nologo -noprofile -command "Write-Host 'OT Performance Assurance Demo' -ForegroundColor Cyan"
powershell -nologo -noprofile -command "Write-Host '———————————————' -ForegroundColor DarkCyan"
echo.

powershell -nologo -noprofile -command "Write-Host '[1/3] Installing backend dependencies...' -ForegroundColor Yellow"
py -3.11 -m pip install fastapi pydantic sqlalchemy aiosqlite networkx python-multipart uvicorn[standard] > nul 2>&1
powershell -nologo -noprofile -command "Write-Host '    ✓ Backend dependencies installed' -ForegroundColor Green"
echo.

powershell -nologo -noprofile -command "Write-Host '[2/3] Installing frontend dependencies...' -ForegroundColor Yellow"
cd frontend
call npm install > nul 2>&1
powershell -nologo -noprofile -command "Write-Host '    ✓ Frontend dependencies installed' -ForegroundColor Green"
echo.

powershell -nologo -noprofile -command "Write-Host '[3/3] Starting servers...' -ForegroundColor Yellow"
echo.
powershell -nologo -noprofile -command "Write-Host 'Backend:  ' -NoNewline -ForegroundColor DarkGray" & powershell -nologo -noprofile -command "Write-Host 'http://localhost:8000' -ForegroundColor Cyan"
powershell -nologo -noprofile -command "Write-Host 'Frontend: ' -NoNewline -ForegroundColor DarkGray" & powershell -nologo -noprofile -command "Write-Host 'http://localhost:5174 (dev) or http://localhost:8000 (share)' -ForegroundColor Cyan"
echo.
powershell -nologo -noprofile -command "Write-Host 'Tip: The browser will open automatically when the frontend is ready.' -ForegroundColor DarkGray"
echo.

start "Backend Server" cmd /k "cd /d %~dp0 && py -3.11 -m uvicorn backend.app.main:app --reload --port 8000"
timeout /t 3 /nobreak > nul
start "Frontend Server" cmd /k "cd /d %~dp0\frontend && npm run dev"

rem Give Vite a moment, then open the browser
timeout /t 4 /nobreak > nul
start "" http://localhost:5174

echo.
powershell -nologo -noprofile -command "Write-Host 'Both servers are starting in new windows.' -ForegroundColor Green"
echo Press Ctrl+C in those windows to stop the servers.
echo.
endlocal
