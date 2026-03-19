@echo off
REM Lottery Analytics HCC - Build & Deploy Helper Script (Windows)
REM This script helps you prepare the project for Vercel deployment

echo.
echo 🎲 Lottery Analytics HCC - Vercel Deployment Helper
echo ==================================================
echo.

REM Step 1: Check Node version
echo ✓ Checking Node.js version...
for /f "tokens=*" %%i in ('node -v') do set node_version=%%i
echo   Node version: %node_version%
echo.

REM Step 2: Install dependencies
echo 📦 Installing dependencies...
call npm install
if errorlevel 1 (
  echo ❌ npm install failed
  exit /b 1
)
echo.

REM Step 3: Build the project
echo 🔨 Building project...
call npm run build
if errorlevel 1 (
  echo ❌ Build failed
  exit /b 1
)
echo.

REM Step 4: Check for required environment variables
echo 🔐 Checking environment variables...
if not exist .env.local (
  echo   ⚠️  .env.local not found. Creating from .env.local.example...
  copy .env.local.example .env.local
  echo   📝 Remember to update GEMINI_API_KEY in .env.local
)
echo.

REM Step 5: Display deployment info
echo ✅ Build successful!
echo.
echo 📋 Next steps:
echo   1. Update GEMINI_API_KEY in .env.local
echo   2. Push to GitHub: git push origin main
echo   3. Connect to Vercel: https://vercel.com/import
echo   4. Or use Vercel CLI: npm install -g vercel ^&^& vercel --prod
echo.
echo 📚 See DEPLOY.md for detailed instructions
echo.
pause
