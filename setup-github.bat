@echo off
setlocal enableextensions
cls

echo Setting up GitHub repository for OT Performance Assurance...
echo.

echo Step 1: Initialize Git repository
git init
git add .
git commit -m "Initial commit: OT Performance Assurance webapp"

echo.
echo Step 2: Create GitHub repository
echo Please go to https://github.com/new and create a new repository named "ot-performance-assurance"
echo Make sure to:
echo - Set it as Public
echo - Don't initialize with README (we already have one)
echo - Don't add .gitignore (we already have one)
echo.

set /p GITHUB_USERNAME="Enter your GitHub username: "
set /p GITHUB_REPO="Enter your repository name (default: ot-performance-assurance): "

if "%GITHUB_REPO%"=="" set GITHUB_REPO=ot-performance-assurance

echo.
echo Step 3: Add remote origin
git remote add origin https://github.com/%GITHUB_USERNAME%/%GITHUB_REPO%.git

echo.
echo Step 4: Push to GitHub
git branch -M main
git push -u origin main

echo.
echo Step 5: Update deploy button
powershell -Command "(Get-Content 'index.html') -replace 'YOUR_USERNAME', '%GITHUB_USERNAME%' | Set-Content 'index.html'"
powershell -Command "(Get-Content 'README.md') -replace 'YOUR_USERNAME', '%GITHUB_USERNAME%' | Set-Content 'README.md'"

echo.
echo Step 6: Commit and push updated files
git add index.html README.md
git commit -m "Update deploy button with GitHub username"
git push

echo.
echo ✅ Setup complete!
echo.
echo Your repository is now at: https://github.com/%GITHUB_USERNAME%/%GITHUB_REPO%
echo.
echo Next steps:
echo 1. Go to https://app.netlify.com/start/deploy?repository=https://github.com/%GITHUB_USERNAME%/%GITHUB_REPO%
echo 2. Click "Connect to GitHub"
echo 3. Click "Deploy site"
echo 4. Your webapp will be live in 2 minutes! 🎉
echo.
pause
endlocal

