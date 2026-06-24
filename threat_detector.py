# threat_detector.py
from scapy.all import sniff, IP, TCP, UDP, ICMP
import logging
import datetime

# Configure logging to file
logging.basicConfig(
    filename="detected_threats.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Define some simple suspicious indicators
SUSPICIOUS_PORTS = [22, 23, 3389]   # SSH, Telnet, RDP
SUSPICIOUS_IPS = ["8.8.8.8"]        # Example: treat Google DNS as suspicious for testing

def log_threat(threat_type, packet, details=""):
    """Log and print detected threats"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    src = packet[IP].src if IP in packet else "Unknown"
    dst = packet[IP].dst if IP in packet else "Unknown"
    message = f"[{timestamp}] ⚠️ {threat_type} detected | SRC: {src} → DST: {dst} {details}"
    print(message)
    logging.info(message)

def detect_threat(packet):
    """Detect suspicious packets"""
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        # ICMP detection (ping)
        if ICMP in packet:
            if dst_ip == "8.8.8.8":  # Flag pings to 8.8.8.8 as suspicious
                log_threat("ICMP Ping", packet, "(Ping to 8.8.8.8 detected)")
            else:
                log_threat("ICMP Traffic", packet, "(General ICMP detected)")

        # TCP suspicious ports
        if TCP in packet:
            sport = packet[TCP].sport
            dport = packet[TCP].dport
            if dport in SUSPICIOUS_PORTS:
                log_threat("Suspicious TCP Port", packet, f"(DPORT={dport})")

        # UDP suspicious ports
        if UDP in packet:
            sport = packet[UDP].sport
            dport = packet[UDP].dport
            if dport in SUSPICIOUS_PORTS:
                log_threat("Suspicious UDP Port", packet, f"(DPORT={dport})")

        # Suspicious IPs
        if src_ip in SUSPICIOUS_IPS or dst_ip in SUSPICIOUS_IPS:
            log_threat("Suspicious IP", packet, f"(Matched with {SUSPICIOUS_IPS})")

def start_detection(interface="Wi-Fi"):
    """Start sniffing and detecting threats"""
    print(f"[+] Starting real-time threat detection on interface: {interface}")
    sniff(iface=interface, prn=detect_threat, store=False)

if __name__ == "__main__":
    start_detection()
