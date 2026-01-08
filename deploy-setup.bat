@echo off
echo ================================================== 
echo 🚀 GhostScript - GitHub ^& Vercel Deployment Setup
echo ==================================================
echo.

REM Step 1: Initialize Git
echo 📦 Step 1: Initialize Git Repository
cd /d "%~dp0"

if exist ".git" (
    echo ✅ Git already initialized
) else (
    git init
    echo ✅ Git initialized
)

REM Step 2: Add all files
echo.
echo 📝 Step 2: Adding files to Git
git add .
echo ✅ Files added

REM Step 3: Create initial commit
echo.
echo 💾 Step 3: Creating initial commit
git diff-index --quiet HEAD -- 2>nul
if errorlevel 1 (
    git commit -m "Initial commit: GhostScript - AI Code Transformer with multi-language support"
    echo ✅ Initial commit created
) else (
    echo ⚠️  No changes to commit
)

REM Step 4: Instructions for GitHub
echo.
echo ==================================================
echo 🎯 Next Steps:
echo ==================================================
echo.
echo 1. Create a GitHub repository:
echo    - Go to: https://github.com/new
echo    - Name: ghostscript
echo    - Make it Public or Private
echo    - DO NOT initialize with README
echo.
echo 2. Push to GitHub (replace YOUR_USERNAME):
echo    git remote add origin https://github.com/YOUR_USERNAME/ghostscript.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Deploy to Vercel:
echo    - Go to: https://vercel.com/new
echo    - Import your GitHub repository
echo    - Click Deploy
echo.
echo 📖 Full guide: See DEPLOYMENT.md
echo ==================================================
echo.
pause
