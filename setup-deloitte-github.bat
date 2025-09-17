@echo off
setlocal enableextensions
cls

echo ========================================
echo  OT Performance Assurance - Deloitte
echo  GitHub Repository Setup
echo ========================================
echo.

echo Step 1: Initialize Git repository
git init
git add .
git commit -m "Initial commit: OT Performance Assurance webapp for Deloitte"

echo.
echo Step 2: GitHub Repository Setup
echo.
echo Please create a new repository on GitHub:
echo 1. Go to https://github.com/new
echo 2. Repository name: ot-performance-assurance
echo 3. Description: Industrial plant visibility dashboard for OT Performance Assurance
echo 4. Set to Public
echo 5. DO NOT initialize with README, .gitignore, or license (we have them)
echo 6. Click "Create repository"
echo.

set GITHUB_ORG=Deloitte-US-Consulting
set REPO_NAME=performance-assurance
set REPO_URL=https://github.com/%GITHUB_ORG%/%REPO_NAME%.git
set DEPLOY_URL=https://app.netlify.com/start/deploy?repository=https://github.com/%GITHUB_ORG%/%REPO_NAME%

echo.
echo Step 3: Add remote origin
git remote add origin %REPO_URL%

echo.
echo Step 4: Push to GitHub
git branch -M main
git push -u origin main

echo.
echo Step 5: Update all files with your GitHub info
powershell -Command "(Get-Content 'index.html') -replace 'yourusername', '%GITHUB_USERNAME%' | Set-Content 'index.html'"
powershell -Command "(Get-Content 'README.md') -replace 'YOUR_USERNAME', '%GITHUB_USERNAME%' | Set-Content 'README.md'"

if not "%GITHUB_ORG%"=="" (
    powershell -Command "(Get-Content 'index.html') -replace 'github.com/%GITHUB_USERNAME%', 'github.com/%GITHUB_ORG%' | Set-Content 'index.html'"
    powershell -Command "(Get-Content 'README.md') -replace 'github.com/%GITHUB_USERNAME%', 'github.com/%GITHUB_ORG%' | Set-Content 'README.md'"
)

echo.
echo Step 6: Commit and push updated files
git add index.html README.md
git commit -m "Update GitHub references for Deloitte deployment"
git push

echo.
echo ========================================
echo  ✅ Setup Complete!
echo ========================================
echo.
echo Repository: %REPO_URL%
echo.
echo Next steps for Netlify deployment:
echo 1. Go to: %DEPLOY_URL%
echo 2. Click "Connect to GitHub"
echo 3. Click "Deploy site"
echo 4. Your webapp will be live in 2 minutes! 🎉
echo.
echo Alternative: Go to https://netlify.com and connect your repository manually
echo.
pause
endlocal
