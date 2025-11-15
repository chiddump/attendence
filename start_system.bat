@echo off
echo Starting YOLO Attendance System...
echo.

echo Starting backend server...
cd /d "%~dp0src\backend"
start "Backend Server" python app.py

echo.
echo Backend server starting on http://127.0.0.1:5000
echo.
echo Opening frontend in browser...
start http://localhost:5500/src/frontend/pages/index.html

echo.
echo System started! Press any key to exit...
pause > nul
