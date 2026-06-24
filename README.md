# Real-Time Threat Monitoring System (RTMS)

A comprehensive network security monitoring system that includes packet sniffing, threat detection, Windows security event monitoring, and a web dashboard.

## Features

- **Packet Sniffing**: Real-time network packet capture and analysis
- **Threat Detection**: Detects malicious IP addresses from a blacklist
- **Windows Security Monitoring**: Monitors login/logoff events and failed login attempts
- **Email Alerts**: Sends email notifications for detected threats
- **Web Dashboard**: Real-time visualization of security metrics

## Setup Instructions

### 1. Install Dependencies

Run the setup script to install all required packages:

```bash
cd sniffing
python setup.py
```

### 2. Configure Email Settings

Edit the `.env` file with your email credentials:

```bash
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password  # Use Gmail App Password
TO_EMAIL=receiver_email@gmail.com
```

**Note**: For Gmail, you need to:
1. Enable 2-factor authentication
2. Generate an App Password (not your regular password)

### 3. Configure Malicious IPs

Edit `resources/malicious_ips.txt` to add IP addresses you want to monitor.

## Running the System

### Run Individual Modules

1. **Packet Sniffer** (requires Admin privileges):
   ```bash
   python packet_sniffer.py
   ```

2. **Threat Detector**:
   ```bash
   python threat_detector.py
   ```

3. **System Log Monitor** (requires Admin privileges):
   ```bash
   python system_log_monitor.py
   ```

4. **Web Dashboard**:
   ```bash
   python dashboard.py
   ```
   Then open: http://localhost:5000

### Run All Modules Together

For full functionality, run these in separate terminals:

1. Terminal 1 (Admin): `python packet_sniffer.py`
2. Terminal 2: `python threat_detector.py`
3. Terminal 3 (Admin): `python system_log_monitor.py`
4. Terminal 4: `python dashboard.py`

## File Structure

```
sniffing/
├── dashboard.py          # Flask web dashboard
├── packet_sniffer.py     # Network packet capture
├── threat_detector.py    # Threat detection logic
├── system_log_monitor.py # Windows security events
├── email_alert.py        # Email notification system
├── requirements.txt      # Python dependencies
├── setup.py             # Installation script
├── .env                 # Email configuration
├── templates/
│   └── index.html       # Dashboard template
├── resources/
│   └── malicious_ips.txt # IP blacklist
└── logs/                # Generated log files
```

## Troubleshooting

### Common Issues

1. **Admin Privileges Required**: Packet sniffing and Windows event monitoring require Administrator rights.

2. **pywin32 Installation**: If Windows event monitoring doesn't work:
   ```bash
   python -m pip install pywin32 --force-reinstall
   python Scripts\pywin32_postinstall.py -install
   ```

3. **Network Interface**: The packet sniffer will ask for your network interface name (e.g., "Wi-Fi", "Ethernet").

4. **Email Configuration**: Ensure you're using App Password for Gmail, not your regular password.

### Testing Email Functionality

Test the email system:
```bash
python email_alert.py
```

## Security Notes

- This tool is for educational and monitoring purposes
- Ensure you have permission to monitor the network you're scanning
- Keep email credentials secure in the `.env` file
- Regularly update the malicious IPs list

## License

This project is for educational purposes. Use responsibly and ethically.
