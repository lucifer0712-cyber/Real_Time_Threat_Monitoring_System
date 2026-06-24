Write-Host "================================================" -ForegroundColor Green
Write-Host "🚀 Starting Real-Time Threat Monitoring System" -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Green
Write-Host ""

# Check email configuration
Write-Host "📧 Checking email configuration..." -ForegroundColor Cyan
$emailConfigured = $false
if (Test-Path ".env") {
    $envContent = Get-Content ".env" -Raw
    if ($envContent -match "EMAIL_ADDRESS" -and $envContent -match "EMAIL_PASSWORD" -and $envContent -match "TO_EMAIL") {
        $emailConfigured = $true
        Write-Host "✅ Email configuration found in .env file" -ForegroundColor Green
    } else {
        Write-Host "⚠️  Email not fully configured in .env file" -ForegroundColor Yellow
        Write-Host "   Check EMAIL_SETUP.md for instructions" -ForegroundColor Yellow
    }
} else {
    Write-Host "❌ .env file not found. Email alerts will not work." -ForegroundColor Red
    Write-Host "   Create .env file with email credentials" -ForegroundColor Yellow
}

# Function to check if running as admin
function Test-Administrator {
    $user = [Security.Principal.WindowsIdentity]::GetCurrent()
    (New-Object Security.Principal.WindowsPrincipal $user).IsInRole([Security.Principal.WindowsBuiltinRole]::Administrator)
}

# Start Dashboard
Write-Host "📊 Starting Dashboard..." -ForegroundColor Cyan
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python dashboard.py" -WindowStyle Normal

Write-Host "⏳ Waiting for dashboard to initialize..." -ForegroundColor Gray
Start-Sleep -Seconds 5

# Start Threat Detector
Write-Host "🔍 Starting Threat Detector..." -ForegroundColor Cyan
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python threat_detector.py" -WindowStyle Normal

Write-Host "⏳ Waiting for threat detector to initialize..." -ForegroundColor Gray
Start-Sleep -Seconds 3

# Check if running as admin for packet sniffer and system monitor
if (Test-Administrator) {
    Write-Host "✅ Running as Administrator" -ForegroundColor Green
    
    # Start Packet Sniffer
    Write-Host "📡 Starting Packet Sniffer..." -ForegroundColor Cyan
    Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python packet_sniffer.py" -WindowStyle Normal
    
    Write-Host "⏳ Waiting for packet sniffer to initialize..." -ForegroundColor Gray
    Start-Sleep -Seconds 3
    
    # Start System Monitor
    Write-Host "🖥️  Starting System Monitor..." -ForegroundColor Cyan
    Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "cd /d C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing && python system_log_monitor.py" -WindowStyle Normal
    
} else {
    Write-Host "⚠️  Not running as Administrator" -ForegroundColor Yellow
    Write-Host "   Some components require admin privileges:" -ForegroundColor Yellow
    Write-Host "   - Packet Sniffer (network monitoring)" -ForegroundColor Yellow
    Write-Host "   - System Monitor (Windows event logs)" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "   To run these components:" -ForegroundColor Yellow
    Write-Host "   1. Right-click on PowerShell" -ForegroundColor Yellow
    Write-Host "   2. Select 'Run as Administrator'" -ForegroundColor Yellow
    Write-Host "   3. Navigate to: C:\Users\HP\Downloads\RTMS1\RTMS1\sniffing" -ForegroundColor Yellow
    Write-Host "   4. Run: python packet_sniffer.py" -ForegroundColor Yellow
    Write-Host "   5. Run: python system_log_monitor.py" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "🌐 Dashboard will be available at: http://localhost:5000" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Components status:" -ForegroundColor White
Write-Host "   ✅ Dashboard - Running" -ForegroundColor Green
Write-Host "   ✅ Threat Detector - Running" -ForegroundColor Green

if ($emailConfigured) {
    Write-Host "   ✅ Email Alerts - Configured" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Email Alerts - Not configured" -ForegroundColor Yellow
}

if (Test-Administrator) {
    Write-Host "   ✅ Packet Sniffer - Running" -ForegroundColor Green
    Write-Host "   ✅ System Monitor - Running" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Packet Sniffer - Needs Admin" -ForegroundColor Yellow
    Write-Host "   ⚠️  System Monitor - Needs Admin" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Press any key to open the dashboard in your browser..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Start-Process "http://localhost:5000"

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "🛡️  RTMS System Started Successfully!" -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "To stop the system, close all command windows." -ForegroundColor Gray
Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
