# RTMS - Quick Start Guide

## 🚀 Getting Started

1. **Install Dependencies** (if not already done):
   ```bash
   cd sniffing
   python setup.py
   ```

2. **Configure Email** (optional):
   Edit `.env` file with your Gmail credentials for email alerts.

3. **Run the System**:

### Option A: Run All Components (Recommended)

Open **4 separate terminal windows** and run:

**Terminal 1 - Packet Sniffer** (Run as Admin):
```bash
cd sniffing
python packet_sniffer.py
```
*When prompted, enter your network interface name (e.g., "Wi-Fi")*

**Terminal 2 - Threat Detector**:
```bash
cd sniffing
python threat_detector.py
```

**Terminal 3 - System Monitor** (Run as Admin):
```bash
cd sniffing
python system_log_monitor.py
```

**Terminal 4 - Dashboard**:
```bash
cd sniffing
python dashboard.py
```

### Option B: Test Individual Components

**Test Email System**:
```bash
cd sniffing
python email_alert.py
```

**Test Threat Detection**:
```bash
cd sniffing
python threat_detector.py test
```

## 🌐 Access the Dashboard

Open your web browser and go to:
```
http://localhost:5000
```

## 📊 Dashboard Features

- **Real-time Statistics**: Live packet counts, threat detection, and failed login monitoring
- **Interactive Charts**: Visual representation of network activity
- **Security Alerts**: Color-coded threat notifications with timestamps
- **System Status**: Component health monitoring

## 🔧 Configuration

### Network Interface
Common Windows interface names:
- `Wi-Fi` (most common)
- `Ethernet`
- `Ethernet 2`
- `Local Area Connection`

### Malicious IPs
Edit `resources/malicious_ips.txt` to add IP addresses to monitor.

### Email Alerts
Configure in `.env` file:
```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
TO_EMAIL=receiver_email@gmail.com
```

## 🐛 Troubleshooting

### Common Issues:

1. **"No interfaces found"** - Run as Administrator
2. **Email not sending** - Use Gmail App Password, not regular password
3. **"File not found" errors** - Make sure packet sniffer runs first to create log files
4. **pywin32 errors** - Run setup script or reinstall pywin32

### Admin Rights Required For:
- Packet Sniffer (packet_sniffer.py)
- System Monitor (system_log_monitor.py)

## 📁 File Structure

```
sniffing/
├── dashboard.py              # Web interface
├── packet_sniffer.py         # Network monitoring
├── threat_detector.py        # Threat analysis
├── system_log_monitor.py     # Windows security events
├── email_alert.py           # Notification system
├── requirements.txt          # Dependencies
├── setup.py                 # Installation
├── .env                     # Configuration
├── templates/
│   └── dashboard_enhanced.html
├── resources/
│   └── malicious_ips.txt
└── logs/                    # Generated logs
```

## 🎯 Usage Tips

1. Start with the packet sniffer first to generate log data
2. The dashboard updates every 3 seconds automatically
3. Check the logs directory for detailed activity records
4. Use the test mode to verify threat detection works

## 🔒 Security Notes

- This is a monitoring tool for educational purposes
- Ensure you have permission to monitor the network
- Keep email credentials secure
- Regularly review and update malicious IP lists

---

**Happy Monitoring! 🛡️**
