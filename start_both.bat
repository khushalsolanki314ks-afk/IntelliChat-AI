@echo off
REM BillMart Chatbot - Complete Startup Script
REM This script starts both backend and frontend servers

echo.
echo ================================================================
echo    BILLMART CHATBOT - COMPLETE STARTUP
echo ================================================================
echo.
echo Starting both backend and frontend servers...
echo.
echo Backend API: http://127.0.0.1:8000
echo Frontend UI: http://localhost:3000
echo API Docs: http://127.0.0.1:8000/docs
echo.
echo Press Ctrl+C in each terminal to stop the servers
echo.
echo ================================================================
echo.

REM Start backend in a new command window
start "BillMart Backend" cmd /k "cd /d %~dp0backend && .\env\Scripts\python start_backend.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak > nul

REM Start frontend in a new command window
start "BillMart Frontend" cmd /k "cd /d %~dp0frontend && set NODE_OPTIONS=--openssl-legacy-provider && npm start"

echo.
echo Both servers are starting...
echo Check the new command windows for status.
echo.
pause
