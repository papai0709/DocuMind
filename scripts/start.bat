@echo off
title Document Chatbot Launcher

:menu
cls
echo ======================================================
echo            Document Chatbot Launcher
echo ======================================================
echo.
echo Choose your web interface:
echo.
echo [1] Streamlit UI (Recommended)
echo [2] Flask UI (Alternative)
echo [3] Check Configuration
echo [4] Exit
echo.
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto streamlit
if "%choice%"=="2" goto flask
if "%choice%"=="3" goto check
if "%choice%"=="4" goto exit
echo Invalid choice. Please try again.
pause
goto menu

:streamlit
echo.
echo Starting Streamlit Web Interface...
echo URL: http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
python launcher.py --ui streamlit
pause
goto menu

:flask
echo.
echo Starting Flask Web Interface...
echo URL: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python launcher.py --ui flask
pause
goto menu

:check
echo.
echo Checking configuration...
python launcher.py --check-only
pause
goto menu

:exit
echo.
echo Goodbye!
exit /b 0
