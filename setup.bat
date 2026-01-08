@echo off
REM GhostScript - Windows Development Setup Script

echo Setting up GhostScript development environment...

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is required but not installed.
    exit /b 1
)

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo Node.js is required but not installed.
    exit /b 1
)

REM Backend setup
echo Setting up backend...
cd backend

REM Create virtual environment
python -m venv venv
call venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

REM Create .env if not exists
if not exist .env (
    copy .env.example .env
    echo Created backend\.env
)

cd ..

REM Frontend setup
echo Setting up frontend...
cd frontend

REM Install dependencies
call npm install

REM Create .env if not exists
if not exist .env (
    echo VITE_API_URL=http://localhost:5000 > .env
    echo Created frontend\.env
)

cd ..

echo.
echo Setup complete!
echo.
echo To start the application:
echo 1. Start MongoDB
echo 2. Start backend: cd backend ^&^& venv\Scripts\activate ^&^& python app.py
echo 3. Start frontend: cd frontend ^&^& npm run dev
echo.
echo Or use Docker: docker-compose up

pause
