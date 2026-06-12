@echo off
REM BillMart Chatbot Backend Startup Script
REM This script starts the backend server

cd /d "%~dp0"
set PYTHONPATH=%CD%

echo.
echo ================================================================
echo    BILLMART CHATBOT - BACKEND SERVER
echo ================================================================
echo.
echo Starting backend server on http://127.0.0.1:8000
echo API Documentation: http://127.0.0.1:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.
echo ================================================================
echo.

.\env\Scripts\python start_backend.py

pause
