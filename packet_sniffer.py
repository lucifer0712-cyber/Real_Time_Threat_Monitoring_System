import os
import sys
from scapy.all import sniff, IP, TCP, UDP, conf
from datetime import datetime
import socket
import time

# === Absolute path handling ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Ensure logs directory exists
LOGS_DIR = os.path.join(BASE_DIR, "logs")
if not os.path.exists(LOGS_DIR):
    os.makedirs(LOGS_DIR)

# File paths (absolute, safe from working dir issues)
PACKET_LOG = os.path.join(BASE_DIR, "logs", "packet_logs.txt")
SNIFFER_LOG = os.path.join(BASE_DIR, "logs", "sniffer_status.log")

def log_status(message):
    """Log status messages to sniffer log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} - {message}\n"
    print(f"[{timestamp}] {message}")
    
    with open(SNIFFER_LOG, "a", encoding='utf-8') as f:
        f.write(log_entry)

def get_hostname(ip):
    """Resolve IP address to hostname."""
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

def get_protocol_name(proto_num):
    """Convert protocol number to human-readable name."""
    protocol_map = {
        1: "ICMP",
        6: "TCP", 
        17: "UDP",
        2: "IGMP",
        89: "OSPF"
    }
    return protocol_map.get(proto_num, f"Proto_{proto_num}")

def process_packet(packet):
    """Process and log each captured packet."""
    if IP in packet:
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        protocol_num = ip_layer.proto
        protocol_name = get_protocol_name(protocol_num)

        src_port = dst_port = "-"
        if TCP in packet:
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
        elif UDP in packet:
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        packet_length = len(packet)
        
        # Get hostnames (fallback to "Unknown" if lookup fails)
        src_hostname = get_hostname(src_ip)
        dst_hostname = get_hostname(dst_ip)

        # Log to console
        print(f"\n\033[92m[+] Packet Captured at {timestamp}\033[0m")
        print(f"    From: \033[94m{src_ip}:{src_port}\033[0m ({src_hostname})")
        print(f"    To:   \033[94m{dst_ip}:{dst_port}\033[0m ({dst_hostname})")
        print(f"    Protocol: \033[93m{protocol_name}\033[0m")
        print(f"    Length: \033[95m{packet_length}\033[0m bytes")

        # Log to file (CSV-style for detector compatibility)
        log_entry = f"{timestamp}, {src_ip}, {src_port}, {dst_ip}, {dst_port}, {protocol_name}, {packet_length}\n"
        with open(PACKET_LOG, "a", encoding='utf-8') as f:
            f.write(log_entry)

def list_interfaces():
    """List all available network interfaces."""
    log_status("Available Network Interfaces:")
    print("\n\033[1mAvailable Network Interfaces:\033[0m")
    print("-" * 40)
    
    interfaces_found = False
    for iface_name, iface_data in conf.ifaces.items():
        if iface_data:
            print(f"• {iface_name}")
            interfaces_found = True
    
    if not interfaces_found:
        print("No interfaces found. Run as Administrator?")
        log_status("ERROR: No network interfaces detected")

def start_sniffing(interface):
    """Start packet sniffing on the specified interface."""
    log_status(f"Starting packet sniffer on interface: {interface}")
    print(f"\n\033[1m🚀 Starting packet capture on {interface}\033[0m")
    print("Press Ctrl+C to stop sniffing...\n")
    
    try:
        sniff(
            iface=interface,
            prn=process_packet,
            store=0,
            filter="ip",  # Only capture IP packets
            timeout=300   # 5 min timeout (remove for continuous sniffing)
        )
    except KeyboardInterrupt:
        log_status("Packet sniffing stopped by user")
        print("\n\033[91m✗ Packet sniffing stopped\033[0m")
    except Exception as e:
        log_status(f"ERROR: {str(e)}")
        print(f"\n\033[91m❌ Error: {e}\033[0m")
        print("Make sure:")
        print("1. You're running as Administrator")
        print("2. The interface name is correct")
        print("3. The interface is active and connected")

def get_windows_interfaces():
    """Get common Windows interface names."""
    return [
        "Wi-Fi", "Ethernet", "Ethernet 2", "Ethernet 3",
        "Local Area Connection", "Wireless Network Connection"
    ]

if __name__ == "__main__":
    log_status("Packet Sniffer started")
    print("\033[1m" + "="*60)
    print("           🛡️  REAL-TIME PACKET SNIFFER")
    print("="*60 + "\033[0m")
    
    # List available interfaces
    list_interfaces()
    
    # Suggest common Windows interfaces
    print(f"\n\033[1mCommon Windows Interfaces:\033[0m")
    for iface in get_windows_interfaces():
        print(f"• {iface}")
    
    print(f"\n\033[1m💡 Tip:\033[0m Run this as Administrator for best results")
    
    # Get user input
    try:
        iface = input("\n\033[1mEnter network interface name: \033[0m").strip()
        
        if not iface:
            print("\033[91m❌ No interface specified. Exiting.\033[0m")
            exit(1)
            
        print(f"\nStarting in 3 seconds...")
        time.sleep(3)
        
        start_sniffing(iface)
        
    except KeyboardInterrupt:
        print("\n\033[91m✗ Operation cancelled by user\033[0m")
    except Exception as e:
        print(f"\n\033[91m❌ Unexpected error: {e}\033[0m")
    
    log_status("Packet Sniffer stopped")
