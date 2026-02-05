@echo off
echo.
echo ==========================================
echo       NGROK PUBLIC URL GENERATOR
echo ==========================================
echo.
echo [IMPORTANT]
echo 1. You MUST have 'run_api.bat' running in another window!
echo 2. You need an NGROK account (It's free).
echo.
echo === STEP 1: AUTHENTICATION ===
echo If you have run this before, just press ENTER to skip.
echo Otherwise, go to: https://dashboard.ngrok.com/get-started/your-authtoken
echo Login and copy your Authtoken (starts with 1w...).
echo.
set /p token="Enter your Authtoken (or press Enter to skip): "
if not "%token%"=="" ngrok config add-authtoken %token%
echo.
echo === STEP 2: STARTING TUNNEL ===
echo Starting tunnel to port 8000...
echo Copy the line that says "Forwarding https://...."
echo.
ngrok http 8000
pause
