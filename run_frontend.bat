@echo off
cd /d "%~dp0frontend"
if exist "node_modules" (
  npm start
) else (
  echo node_modules not found. Run "npm install" inside the frontend folder first.
)
