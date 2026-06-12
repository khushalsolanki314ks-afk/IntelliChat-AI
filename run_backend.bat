@echo off
cd /d "%~dp0backend"
if exist "env\Scripts\python.exe" (
  "env\Scripts\python.exe" -m uvicorn api_server.main:app --host 0.0.0.0 --port 8000 --reload
) else (
  echo Python virtual environment not found in backend\env
  echo Please create or activate the backend venv first.
)
pause
