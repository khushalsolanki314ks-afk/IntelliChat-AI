@echo off
cd /d "%~dp0"
set PYTHONPATH=%CD%
.\env\Scripts\python -m uvicorn api_server.main:app --host 127.0.0.1 --port 8000
pause
