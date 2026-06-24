# dashboard.py
from flask import Flask, render_template, jsonify, request
import os
import json
from datetime import datetime
import subprocess
import sys

app = Flask(__name__)

# === Absolute path handling ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.path.join(BASE_DIR, "logs")
THREAT_LOG = os.path.join(LOGS_DIR, "threat_alerts.txt")
PACKET_LOG = os.path.join(LOGS_DIR, "packet_logs.txt")
SYSTEM_LOG = os.path.join(LOGS_DIR, "system_alerts.txt")

# Ensure logs directory exists
if not os.path.exists(LOGS_DIR):
    os.makedirs(LOGS_DIR)

# Ensure log files exist
for log_file in [THREAT_LOG, PACKET_LOG, SYSTEM_LOG]:
    if not os.path.exists(log_file):
        with open(log_file, "w", encoding='utf-8') as f:
            f.write(f"Log file created at {datetime.now()}\n")

# === Start other modules automatically ===
modules_to_run = [
    "packet_sniffer.py",
    "threat_detector.py",
    "wifi_spoof_detector.py"
]

processes = []
for module in modules_to_run:
    module_path = os.path.join(BASE_DIR, module)
    if os.path.exists(module_path):
        p = subprocess.Popen([sys.executable, module_path])
        processes.append(p)
        print(f"✅ Started {module}")
    else:
        print(f"⚠️ Module not found: {module_path}")

# === Helper function to read log files ===
def read_log_file(file_path):
    """Read log file and return lines, handling file not found."""
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            return f.readlines()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return []

# === Flask Routes ===
@app.route("/")
def index():
    return render_template("dashboard_enhanced.html")

@app.route("/data")
def get_data():
    threat_lines = read_log_file(THREAT_LOG)
    packet_lines = read_log_file(PACKET_LOG)
    system_lines = read_log_file(SYSTEM_LOG)

    total_packets = len(packet_lines)
    threats = len(threat_lines)
    failed_logins = sum(1 for line in system_lines if "Failed login" in line)

    recent_alerts = []
    for line in threat_lines[-20:]:
        recent_alerts.append(f"THREAT: {line.strip()}")
    for line in system_lines[-10:]:
        recent_alerts.append(f"SYSTEM: {line.strip()}")
    recent_alerts.sort(reverse=True)

    recent_packets = []
    for line in packet_lines[-50:]:
        if line.strip():
            parts = line.strip().split(', ')
            if len(parts) >= 7:
                recent_packets.append({
                    "timestamp": parts[0],
                    "src_ip": parts[1],
                    "src_port": parts[2],
                    "dst_ip": parts[3],
                    "dst_port": parts[4],
                    "protocol": parts[5],
                    "length": parts[6]
                })

    return jsonify({
        "packets": total_packets,
        "threats": threats,
        "failed_logins": failed_logins,
        "alerts": recent_alerts[-15:],
        "recent_packets": recent_packets[-20:]
    })

@app.route("/packet-logs")
def get_packet_logs():
    packet_lines = read_log_file(PACKET_LOG)
    all_packets = []
    for line in packet_lines:
        if line.strip():
            parts = line.strip().split(', ')
            if len(parts) >= 7:
                all_packets.append({
                    "timestamp": parts[0],
                    "src_ip": parts[1],
                    "src_port": parts[2],
                    "dst_ip": parts[3],
                    "dst_port": parts[4],
                    "protocol": parts[5],
                    "length": parts[6]
                })

    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 50, type=int)
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page

    return jsonify({
        "total_packets": len(all_packets),
        "page": page,
        "per_page": per_page,
        "total_pages": (len(all_packets) + per_page - 1) // per_page,
        "packets": all_packets[start_idx:end_idx]
    })

@app.route("/logs")
def get_logs():
    return jsonify({
        "threat_alerts": read_log_file(THREAT_LOG)[-50:],
        "packet_logs": read_log_file(PACKET_LOG)[-50:],
        "system_alerts": read_log_file(SYSTEM_LOG)[-50:]
    })

@app.route("/status")
def get_status():
    components = {
        "packet_sniffer": "ready",
        "threat_detector": "active" if os.path.exists(THREAT_LOG) else "inactive",
        "email_alerts": "ready",
        "dashboard": "running",
        "wifi_spoof_detector": "ready",
        "file_sharing_monitor": "ready",
        "ip_blocker": "ready",
        "system_monitor": "ready"
    }

    try:
        if os.path.exists(PACKET_LOG) and os.path.getsize(PACKET_LOG) > 100:
            components["packet_sniffer"] = "active"
        if os.path.exists("logs/wifi_security.log"):
            components["wifi_spoof_detector"] = "active"
        if os.path.exists("logs/file_sharing_monitor.log"):
            components["file_sharing_monitor"] = "active"
        if os.path.exists("logs/ip_blocker.log"):
            components["ip_blocker"] = "active"
        if os.path.exists(SYSTEM_LOG):
            components["system_monitor"] = "active"
    except:
        pass

    return jsonify({
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "components": components,
        "system_info": {
            "hostname": os.environ.get('COMPUTERNAME', 'Unknown'),
            "platform": os.name,
            "log_files": len([f for f in os.listdir(LOGS_DIR) if f.endswith('.txt') or f.endswith('.log')])
        }
    })

# === Main entry point ===
if __name__ == "__main__":
    try:
        print("🚀 Starting RTMS Dashboard and modules...")
        print("📊 Dashboard available at: http://localhost:5000")
        app.run(debug=True, host='0.0.0.0', port=5000)
    finally:
        # Terminate child processes when dashboard stops
        for p in processes:
            p.terminate()
            print(f"🛑 Terminated {p.args[-1]}")
