@echo off
cd /d "%~dp0backend"
start "BillMart Backend" cmd /k "if exist \"env\Scripts\python.exe\" (\"env\Scripts\python.exe\" -m uvicorn api_server.main:app --host 127.0.0.1 --port 8000 --reload) else (echo Backend venv not found)"
cd /d "%~dp0frontend"
start "BillMart Frontend" cmd /k "npm start"
exit /b
