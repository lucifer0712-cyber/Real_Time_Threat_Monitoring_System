import subprocess
import time
from datetime import datetime
import os

# Log file paths
IP_BLOCKER_LOG = "logs/ip_blocker.log"
BLOCKED_IPS_FILE = "logs/blocked_ips.txt"

def log_blocker_status(message, level="INFO"):
    """Log IP blocker status messages."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} - {level} - {message}\n"
    
    print(f"[{timestamp}] {message}")
    
    with open(IP_BLOCKER_LOG, "a", encoding='utf-8') as f:
        f.write(log_entry)

def get_blocked_ips():
    """Get currently blocked IPs from Windows Firewall."""
    blocked_ips = set()
    
    try:
        # Check inbound blocked IPs
        result = subprocess.run(
            ['netsh', 'advfirewall', 'firewall', 'show', 'rule', 'name=all'],
            capture_output=True, text=True
        )
        
        # Parse output for blocked IPs
        for line in result.stdout.split('\n'):
            if 'RemoteIP:' in line:
                ips = line.split('RemoteIP:')[1].strip()
                if ips != 'Any':
                    blocked_ips.update(ips.split(','))
        
        return blocked_ips
        
    except Exception as e:
        log_blocker_status(f"Error getting blocked IPs: {e}", "ERROR")
        return set()

def block_ip(ip_address, reason="Malicious activity"):
    """Block an IP address using Windows Firewall."""
    try:
        # Create firewall rule to block the IP
        rule_name = f"Block_{ip_address.replace('.', '_')}"
        
        result = subprocess.run([
            'netsh', 'advfirewall', 'firewall', 'add', 'rule',
            f'name={rule_name}',
            'dir=in',
            f'action=block',
            f'remoteip={ip_address}',
            'protocol=any',
            'enable=yes'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            log_blocker_status(f"Successfully blocked IP: {ip_address} - {reason}", "SUCCESS")
            
            # Log to blocked IPs file
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(BLOCKED_IPS_FILE, "a", encoding='utf-8') as f:
                f.write(f"{timestamp}, {ip_address}, {reason}\n")
                
            return True
        else:
            log_blocker_status(f"Failed to block IP {ip_address}: {result.stderr}", "ERROR")
            return False
            
    except Exception as e:
        log_blocker_status(f"Error blocking IP {ip_address}: {e}", "ERROR")
        return False

def unblock_ip(ip_address):
    """Unblock an IP address from Windows Firewall."""
    try:
        # Find and remove the blocking rule
        rule_pattern = f"Block_{ip_address.replace('.', '_')}"
        
        result = subprocess.run([
            'netsh', 'advfirewall', 'firewall', 'delete', 'rule',
            f'name={rule_pattern}'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            log_blocker_status(f"Successfully unblocked IP: {ip_address}", "SUCCESS")
            return True
        else:
            log_blocker_status(f"Failed to unblock IP {ip_address}: {result.stderr}", "ERROR")
            return False
            
    except Exception as e:
        log_blocker_status(f"Error unblocking IP {ip_address}: {e}", "ERROR")
        return False

def auto_block_malicious_ips():
    """Automatically block IPs from threat alerts."""
    threat_file = "logs/threat_alerts.txt"
    blocked_ips = get_blocked_ips()
    
    if not os.path.exists(threat_file):
        return []
    
    newly_blocked = []
    
    try:
        with open(threat_file, "r", encoding='utf-8') as f:
            for line in f.readlines()[-50:]:  # Check last 50 alerts
                if 'THREAT' in line and 'MALICIOUS_IP' in line:
                    parts = line.split(',')
                    if len(parts) >= 6:
                        ip_address = parts[4].strip()  # Source IP
                        
                        # Check if IP is already blocked
                        if ip_address not in blocked_ips and ip_address != 'Unknown':
                            if block_ip(ip_address, "Automated block from threat detection"):
                                newly_blocked.append(ip_address)
                                blocked_ips.add(ip_address)
        
        return newly_blocked
        
    except Exception as e:
        log_blocker_status(f"Error in auto-blocking: {e}", "ERROR")
        return []

def monitor_and_block():
    """Continuous monitoring and automatic IP blocking."""
    log_blocker_status("Starting IP blocker monitor", "INFO")
    
    # Create log files if they don't exist
    if not os.path.exists("logs"):
        os.makedirs("logs")
    
    # Create blocked IPs file if it doesn't exist
    if not os.path.exists(BLOCKED_IPS_FILE):
        with open(BLOCKED_IPS_FILE, "w", encoding='utf-8') as f:
            f.write("Blocked IPs Log - Started at {datetime.now()}\n")
    
    scan_count = 0
    
    try:
        while True:
            scan_count += 1
            log_blocker_status(f"IP blocker scan #{scan_count}", "INFO")
            
            # Get current blocked IPs
            current_blocked = get_blocked_ips()
            log_blocker_status(f"Currently blocked IPs: {len(current_blocked)}", "INFO")
            
            # Auto-block malicious IPs from threats
            newly_blocked = auto_block_malicious_ips()
            
            if newly_blocked:
                log_blocker_status(f"Newly blocked IPs: {newly_blocked}", "SUCCESS")
            else:
                log_blocker_status("No new IPs to block", "INFO")
            
            # Wait before next scan
            time.sleep(60)  # Scan every minute
            
    except KeyboardInterrupt:
        log_blocker_status("IP blocker monitoring stopped by user", "INFO")
    except Exception as e:
        log_blocker_status(f"IP blocker monitoring error: {e}", "ERROR")

def manual_block_ip(ip_address, reason="Manual block"):
    """Manually block an IP address."""
    return block_ip(ip_address, reason)

def manual_unblock_ip(ip_address):
    """Manually unblock an IP address."""
    return unblock_ip(ip_address)

def show_blocked_ips():
    """Show currently blocked IP addresses."""
    blocked_ips = get_blocked_ips()
    print("\nCurrently Blocked IP Addresses:")
    print("-" * 40)
    for ip in blocked_ips:
        print(f"• {ip}")
    print("-" * 40)
    print(f"Total: {len(blocked_ips)} IPs blocked")
    return blocked_ips

if __name__ == "__main__":
    print("="*60)
    print("           🚫 IP BLOCKING SYSTEM")
    print("="*60)
    
    # Show current blocked IPs
    show_blocked_ips()
    
    print("\nOptions:")
    print("1. Start automatic IP blocking monitor")
    print("2. Manually block an IP")
    print("3. Manually unblock an IP")
    print("4. Show blocked IPs")
    print("5. Exit")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            print("\nStarting automatic IP blocking...")
            print("Press Ctrl+C to stop\n")
            monitor_and_block()
            
        elif choice == "2":
            ip = input("Enter IP address to block: ").strip()
            reason = input("Enter reason for blocking: ").strip() or "Manual block"
            manual_block_ip(ip, reason)
            
        elif choice == "3":
            ip = input("Enter IP address to unblock: ").strip()
            manual_unblock_ip(ip)
            
        elif choice == "4":
            show_blocked_ips()
            
        elif choice == "5":
            print("Exiting IP blocker.")
            
        else:
            print("Invalid choice.")
            
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
    except Exception as e:
        print(f"Error: {e}")
