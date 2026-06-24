import subprocess
import re
import time
from datetime import datetime
import os

# Log file paths
WIFI_LOG = "logs/wifi_security.log"
SPOOF_ALERTS = "logs/wifi_spoof_alerts.txt"

def log_wifi_status(message, level="INFO"):
    """Log WiFi security status messages."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} - {level} - {message}\n"
    
    print(f"[{timestamp}] {message}")
    
    with open(WIFI_LOG, "a", encoding='utf-8') as f:
        f.write(log_entry)

def log_spoof_alert(message):
    """Log WiFi spoofing alerts."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert_entry = f"{timestamp} - {message}\n"
    
    print(f"\033[91m🚨 WIFI SPOOF ALERT: {message}\033[0m")
    
    with open(SPOOF_ALERTS, "a", encoding='utf-8') as f:
        f.write(alert_entry)

def get_wifi_networks():
    """Scan for available WiFi networks using netsh."""
    try:
        result = subprocess.run(
            ['netsh', 'wlan', 'show', 'networks', 'mode=bssid'],
            capture_output=True, text=True, timeout=30
        )
        return result.stdout
    except subprocess.TimeoutExpired:
        log_wifi_status("WiFi scan timed out", "WARNING")
        return ""
    except Exception as e:
        log_wifi_status(f"Error scanning WiFi: {e}", "ERROR")
        return ""

def parse_wifi_networks(scan_output):
    """Parse WiFi network information from netsh output."""
    networks = []
    current_network = {}
    
    for line in scan_output.split('\n'):
        line = line.strip()
        
        if 'SSID' in line and 'BSSID' not in line:
            if current_network:
                networks.append(current_network)
            current_network = {'ssid': line.split(':', 1)[1].strip()}
        
        elif 'BSSID' in line:
            current_network['bssid'] = line.split(':', 1)[1].strip()
        
        elif 'Signal' in line:
            current_network['signal'] = line.split(':', 1)[1].strip()
        
        elif 'Channel' in line:
            current_network['channel'] = line.split(':', 1)[1].strip()
    
    if current_network:
        networks.append(current_network)
    
    return networks

def detect_wifi_spoofing(networks):
    """Detect potential WiFi spoofing attacks."""
    spoof_alerts = []
    
    # Group networks by SSID
    networks_by_ssid = {}
    for network in networks:
        ssid = network.get('ssid', 'Unknown')
        if ssid not in networks_by_ssid:
            networks_by_ssid[ssid] = []
        networks_by_ssid[ssid].append(network)
    
    # Check for evil twin (multiple BSSIDs for same SSID)
    for ssid, net_list in networks_by_ssid.items():
        if len(net_list) > 1 and ssid != 'Unknown':
            bssids = [net.get('bssid', 'Unknown') for net in net_list]
            alert_msg = f"Multiple access points for SSID '{ssid}': {bssids}"
            spoof_alerts.append(alert_msg)
            log_spoof_alert(alert_msg)
    
    # Check for common malicious SSID patterns
    malicious_patterns = [
        'Free WiFi', 'Public WiFi', 'Airport WiFi', 'Hotel WiFi',
        'Starbucks WiFi', 'McDonald Free WiFi', 'ATT WiFi'
    ]
    
    for network in networks:
        ssid = network.get('ssid', '')
        for pattern in malicious_patterns:
            if pattern.lower() in ssid.lower():
                alert_msg = f"Suspicious SSID detected: '{ssid}'"
                spoof_alerts.append(alert_msg)
                log_spoof_alert(alert_msg)
    
    return spoof_alerts

def monitor_wifi_security():
    """Continuous WiFi security monitoring."""
    log_wifi_status("Starting WiFi security monitor", "INFO")
    
    # Create log files if they don't exist
    if not os.path.exists("logs"):
        os.makedirs("logs")
    
    known_networks = set()
    scan_count = 0
    
    try:
        while True:
            scan_count += 1
            log_wifi_status(f"WiFi scan #{scan_count}", "INFO")
            
            # Scan for networks
            scan_output = get_wifi_networks()
            networks = parse_wifi_networks(scan_output)
            
            if networks:
                log_wifi_status(f"Found {len(networks)} WiFi networks", "INFO")
                
                # Detect new networks
                current_ssids = {net['ssid'] for net in networks if 'ssid' in net}
                new_networks = current_ssids - known_networks
                
                if new_networks:
                    log_wifi_status(f"New networks detected: {new_networks}", "WARNING")
                    known_networks.update(new_networks)
                
                # Check for spoofing
                alerts = detect_wifi_spoofing(networks)
                
                if not alerts:
                    log_wifi_status("No WiFi spoofing detected", "INFO")
            
            # Wait before next scan
            time.sleep(60)  # Scan every minute
            
    except KeyboardInterrupt:
        log_wifi_status("WiFi monitoring stopped by user", "INFO")
    except Exception as e:
        log_wifi_status(f"WiFi monitoring error: {e}", "ERROR")

def get_wifi_interface_info():
    """Get information about WiFi interfaces."""
    try:
        result = subprocess.run(
            ['netsh', 'wlan', 'show', 'interfaces'],
            capture_output=True, text=True
        )
        return result.stdout
    except Exception as e:
        log_wifi_status(f"Error getting interface info: {e}", "ERROR")
        return ""

if __name__ == "__main__":
    print("="*60)
    print("           📶 WIFI SECURITY MONITOR")
    print("="*60)
    
    # Show WiFi interface information
    interface_info = get_wifi_interface_info()
    if interface_info:
        print("WiFi Interface Information:")
        print("-" * 40)
        for line in interface_info.split('\n'):
            if any(keyword in line for keyword in ['Name', 'Description', 'State', 'SSID']):
                print(line.strip())
        print("-" * 40)
    
    print("\nStarting WiFi security monitoring...")
    print("Press Ctrl+C to stop\n")
    
    monitor_wifi_security()
