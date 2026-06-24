import os
import time
import psutil
from datetime import datetime
import subprocess

# Log file paths
FILE_SHARING_LOG = "logs/file_sharing_monitor.log"
SHARING_ALERTS = "logs/file_sharing_alerts.txt"

def log_sharing_status(message, level="INFO"):
    """Log file sharing monitoring status."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} - {level} - {message}\n"
    
    print(f"[{timestamp}] {message}")
    
    with open(FILE_SHARING_LOG, "a", encoding='utf-8') as f:
        f.write(log_entry)

def log_sharing_alert(message):
    """Log file sharing alerts."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert_entry = f"{timestamp} - {message}\n"
    
    print(f"\033[91m🚨 FILE SHARING ALERT: {message}\033[0m")
    
    with open(SHARING_ALERTS, "a", encoding='utf-8') as f:
        f.write(alert_entry)

def check_windows_sharing_services():
    """Check if Windows file sharing services are running."""
    sharing_services = [
        "Server",           # File and Printer Sharing
        "LanmanServer",     # Server service
        "LanmanWorkstation", # Workstation service
        "FDResPub",         # Function Discovery Resource Publication
        "SSDPSRV",          # SSDP Discovery
        "UPnPHost",         # UPnP Device Host
    ]
    
    running_services = []
    
    try:
        for service in sharing_services:
            result = subprocess.run(
                ['sc', 'query', service],
                capture_output=True, text=True
            )
            if "RUNNING" in result.stdout:
                running_services.append(service)
        
        return running_services
        
    except Exception as e:
        log_sharing_status(f"Error checking services: {e}", "ERROR")
        return []

def check_network_shares():
    """Check for active network shares."""
    try:
        result = subprocess.run(
            ['net', 'share'],
            capture_output=True, text=True
        )
        
        shares = []
        for line in result.stdout.split('\n'):
            if line.strip() and not line.startswith('Share name') and not line.startswith('---'):
                share_name = line.split()[0]
                if share_name and share_name != 'The':
                    shares.append(share_name)
        
        return shares
        
    except Exception as e:
        log_sharing_status(f"Error checking network shares: {e}", "ERROR")
        return []

def check_smb_connections():
    """Check for active SMB connections."""
    try:
        connections = []
        for conn in psutil.net_connections(kind='tcp'):
            if conn.laddr and conn.raddr:
                if conn.laddr.port == 445 or conn.raddr.port == 445:  # SMB port
                    connections.append({
                        'local': f"{conn.laddr.ip}:{conn.laddr.port}",
                        'remote': f"{conn.raddr.ip}:{conn.raddr.port}",
                        'status': conn.status
                    })
        return connections
    except Exception as e:
        log_sharing_status(f"Error checking SMB connections: {e}", "ERROR")
        return []

def check_shared_folders():
    """Check for shared folders on the system."""
    shared_folders = []
    
    # Common shared folder locations
    common_share_locations = [
        "C:\\Users\\Public",
        "C:\\Share",
        "C:\\Shared",
        os.path.expanduser("~\\Desktop\\Shared"),
        os.path.expanduser("~\\Documents\\Shared")
    ]
    
    for location in common_share_locations:
        if os.path.exists(location):
            # Check if folder has sharing permissions
            try:
                result = subprocess.run(
                    ['net', 'share', location.split('\\')[-1]],
                    capture_output=True, text=True
                )
                if "was shared successfully" not in result.stderr:
                    shared_folders.append(location)
            except:
                shared_folders.append(location)
    
    return shared_folders

def detect_unauthorized_sharing():
    """Detect unauthorized file sharing activities."""
    alerts = []
    
    # Check running sharing services
    running_services = check_windows_sharing_services()
    if running_services:
        alert_msg = f"File sharing services running: {running_services}"
        alerts.append(alert_msg)
        log_sharing_alert(alert_msg)
    
    # Check network shares
    network_shares = check_network_shares()
    if network_shares:
        alert_msg = f"Active network shares detected: {network_shares}"
        alerts.append(alert_msg)
        log_sharing_alert(alert_msg)
    
    # Check SMB connections
    smb_connections = check_smb_connections()
    if smb_connections:
        alert_msg = f"SMB connections active: {len(smb_connections)} connections"
        alerts.append(alert_msg)
        log_sharing_alert(alert_msg)
        for conn in smb_connections:
            log_sharing_alert(f"  - {conn['local']} <-> {conn['remote']} ({conn['status']})")
    
    # Check shared folders
    shared_folders = check_shared_folders()
    if shared_folders:
        alert_msg = f"Potential shared folders: {shared_folders}"
        alerts.append(alert_msg)
        log_sharing_alert(alert_msg)
    
    return alerts

def monitor_file_sharing():
    """Continuous file sharing monitoring."""
    log_sharing_status("Starting file sharing monitor", "INFO")
    
    # Create log files if they don't exist
    if not os.path.exists("logs"):
        os.makedirs("logs")
    
    scan_count = 0
    baseline_established = False
    baseline_services = set()
    baseline_shares = set()
    
    try:
        while True:
            scan_count += 1
            log_sharing_status(f"File sharing scan #{scan_count}", "INFO")
            
            # Establish baseline on first scan
            if not baseline_established:
                baseline_services = set(check_windows_sharing_services())
                baseline_shares = set(check_network_shares())
                baseline_established = True
                log_sharing_status("Baseline established", "INFO")
                continue
            
            # Detect changes from baseline
            current_services = set(check_windows_sharing_services())
            current_shares = set(check_network_shares())
            
            # Check for new services
            new_services = current_services - baseline_services
            if new_services:
                alert_msg = f"New sharing services started: {new_services}"
                log_sharing_alert(alert_msg)
                baseline_services = current_services
            
            # Check for new shares
            new_shares = current_shares - baseline_shares
            if new_shares:
                alert_msg = f"New network shares created: {new_shares}"
                log_sharing_alert(alert_msg)
                baseline_shares = current_shares
            
            # General sharing detection
            alerts = detect_unauthorized_sharing()
            
            if not alerts:
                log_sharing_status("No unauthorized file sharing detected", "INFO")
            
            # Wait before next scan
            time.sleep(30)  # Scan every 30 seconds
            
    except KeyboardInterrupt:
        log_sharing_status("File sharing monitoring stopped by user", "INFO")
    except Exception as e:
        log_sharing_status(f"File sharing monitoring error: {e}", "ERROR")

if __name__ == "__main__":
    print("="*60)
    print("           📁 FILE SHARING MONITOR")
    print("="*60)
    
    print("\nStarting file sharing monitoring...")
    print("Press Ctrl+C to stop\n")
    
    monitor_file_sharing()
