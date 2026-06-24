# RTMS - Real-Time Threat Monitoring System

## 🚀 Complete System Overview

The RTMS system is now fully integrated with email alerts and a comprehensive web dashboard. Here's what has been implemented:

## 📋 System Components

### 1. **Dashboard Web Interface** (`dashboard.py`)
- Real-time web dashboard at `http://localhost:5000`
- JSON API endpoints: `/data`, `/logs`, `/status`
- Enhanced HTML templates with modern UI

### 2. **Packet Sniffer** (`packet_sniffer.py`)
- Real-time network packet capture
- Color-coded console output
- Logs packets to `logs/packet_logs.txt`
- Requires Administrator privileges

### 3. **Threat Detector** (`threat_detector.py`)
- Monitors packet logs for suspicious activity
- Uses malicious IP list from `resources/malicious_ips.txt`
- Triggers email alerts for detected threats
- Logs threats to `logs/threat_alerts.txt`

### 4. **Email Alert System** (`email_alert.py`)
- **Enhanced email functionality** with HTML formatting
- **Gmail App Password support** (secure authentication)
- **Multiple email templates** for different alert types
- **Comprehensive error handling** and configuration checking

### 5. **System Monitor** (`system_log_monitor.py`)
- Windows event log monitoring
- Failed login attempt detection
- System status monitoring

## 📧 Email Alert Configuration

### Setup Requirements:
1. **Gmail account** with 2-Factor Authentication enabled
2. **App Password** generated from Google Account settings
3. **.env file** with proper credentials:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
TO_EMAIL=recipient@example.com
```

### Email Features:
- 🚨 **Threat Alerts**: Malicious IP detection notifications
- 📊 **Status Updates**: System component status changes
- 🎨 **HTML Formatting**: Professional email templates
- 🔒 **Secure Authentication**: App passwords instead of regular passwords

## 🚀 Startup Options

### Option 1: PowerShell (Recommended)
```bash
cd RTMS1/sniffing
.\start_rtms.ps1
```

### Option 2: Batch File
```bash
cd RTMS1/sniffing
start_rtms.bat
```

### Option 3: Manual Startup
1. **Dashboard**: `python dashboard.py`
2. **Threat Detector**: `python threat_detector.py`
3. **Packet Sniffer** (Admin): `python packet_sniffer.py`
4. **System Monitor** (Admin): `python system_log_monitor.py`

## 🔧 Configuration Files

### `.env` - Email Configuration
```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
TO_EMAIL=recipient@example.com
# Optional: Custom SMTP settings
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
SMTP_USE_SSL=True
```

### `resources/malicious_ips.txt` - Threat Database
```
# Add malicious IP addresses here
8.8.8.8
192.168.1.119
malicious.example.com
```

## 🎯 Testing the System

### Test Email Configuration:
```bash
python email_alert.py
```

### Test Threat Detection:
```bash
python threat_detector.py test
```

### Test Packet Sniffer:
```bash
python packet_sniffer.py
```

## 📊 Dashboard Features

- **Real-time Statistics**: Packets, threats, failed logins
- **Interactive Charts**: Doughnut, pie, and bar charts
- **Live Alerts**: Real-time security alert display
- **Packet Logs**: Filterable and paginated packet history
- **System Status**: Component health monitoring

## 🔒 Security Features

- **Network Monitoring**: Real-time packet analysis
- **Threat Detection**: Malicious IP blocking
- **Email Alerts**: Instant notification system
- **Log Analysis**: Comprehensive logging and analysis
- **Access Control**: Admin privileges for sensitive operations

## 🛠️ Troubleshooting

### Common Issues:

1. **Email Authentication Failed**
   - Use App Password, not regular password
   - Enable 2-Factor Authentication on Gmail
   - Check `.env` file formatting

2. **Packet Sniffer Not Working**
   - Run as Administrator
   - Check network interface name
   - Verify firewall settings

3. **Dashboard Not Loading**
   - Check if port 5000 is available
   - Verify Python dependencies are installed

### Dependencies:
- Python 3.6+
- Flask (`pip install flask`)
- python-dotenv (`pip install python-dotenv`)
- scapy (`pip install scapy`)
- smtplib (built-in)

## 📈 Performance Monitoring

The system includes:
- Real-time packet rate monitoring
- Threat detection statistics
- System component health checks
- Email delivery success tracking
- Comprehensive logging for debugging

---

**Status**: ✅ **SYSTEM READY FOR DEPLOYMENT**

All components are integrated and tested. Follow the setup guides to configure email alerts and start monitoring your network!
