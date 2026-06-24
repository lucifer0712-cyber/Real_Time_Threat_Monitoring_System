@echo off
echo ================================================
echo 🚀 Starting Real-Time Threat Monitoring System
echo ================================================
echo.

REM Check email configuration
echo 📧 Checking email configuration...
if exist ".env" (
    findstr "EMAIL_ADDRESS" ".env" >nul && findstr "EMAIL_PASSWORD" ".env" >nul && findstr "TO_EMAIL" ".env" >nul && (
        echo ✅ Email configuration found in .env file
        set EMAIL_CONFIGURED=1
    ) || (
        echo ⚠️  Email not fully configured in .env file
        echo    Check EMAIL_SETUP.md for instructions
        set EMAIL_CONFIGURED=0
    )
) else (
    echo ❌ .env file not found. Email alerts will not work.
    echo    Create .env file with email credentials
    set EMAIL_CONFIGURED=0
)

echo 📊 Starting Dashboard...
start cmd /k "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python dashboard.py"

echo ⏳ Waiting for dashboard to initialize...
timeout /t 5 /nobreak >nul

echo 🔍 Starting Threat Detector...
start cmd /k "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python threat_detector.py"

echo ⏳ Waiting for threat detector to initialize...
timeout /t 3 /nobreak >nul

echo 📡 Starting Packet Sniffer (Run as Admin)...
echo Please run the packet sniffer manually as Administrator:
echo 1. Right-click on Command Prompt
echo 2. Select "Run as administrator"
echo 3. Run: cd C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing
echo 4. Run: python packet_sniffer.py
echo 5. When prompted, enter your network interface (e.g., "Wi-Fi")

echo.
echo 🖥️  Starting System Monitor (Run as Admin)...
echo Please run the system monitor manually as Administrator:
echo 1. Right-click on Command Prompt
echo 2. Select "Run as administrator"
echo 3. Run: cd C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing
echo 4. Run: python system_log_monitor.py

echo.
echo 🌐 Dashboard will be available at: http://localhost:5000
echo.
echo 📋 Components started:
echo    ✅ Dashboard - Running
echo    ✅ Threat Detector - Running

if "%EMAIL_CONFIGURED%"=="1" (
    echo    ✅ Email Alerts - Configured
) else (
    echo    ⚠️  Email Alerts - Not configured
)

echo    ⚠️  Packet Sniffer - Needs Admin (run manually)
echo    ⚠️  System Monitor - Needs Admin (run manually)
echo.
echo Press any key to open the dashboard in your browser...
pause >nul

start http://localhost:5000

echo.
echo ================================================
echo 🛡️  RTMS System Started Successfully!
echo ================================================
echo.
echo To stop the system, close all command windows.
pause
