import signal
import threading
import time
import queue
from dotenv import load_dotenv

# Local imports
from db import DB
from packet_sniffer import PacketSniffer
from threat_detector import ThreatDetector
from email_alert import EmailAlerter
from ip_blocker import IPBlocker
from config import Config

load_dotenv()

STOP_EVENT = threading.Event()


class Supervisor:
    def __init__(self):
        self.q = queue.Queue()
        self.threads = []

        # Initialize components
        self.db = DB(Config.DB_PATH)
        self.alerter = EmailAlerter(self.db)
        self.blocker = IPBlocker()

    def start_components(self):
        """Start all components in daemon threads."""

        # Packet Sniffer
        sniffer = PacketSniffer(self.q, stop_event=STOP_EVENT)
        t_sniff = threading.Thread(target=sniffer.run, name="sniffer", daemon=True)
        self.threads.append(t_sniff)

        # Threat Detector
        detector = ThreatDetector(self.q, self.db, self.alerter, self.blocker, stop_event=STOP_EVENT)
        t_det = threading.Thread(target=detector.run, name="detector", daemon=True)
        self.threads.append(t_det)

        # Start threads
        for t in self.threads:
            t.start()
        print("[supervisor] Components started")

    def stop(self):
        """Stop all threads and close resources."""
        STOP_EVENT.set()
        for t in self.threads:
            t.join(timeout=3)
        self.db.close()
        print("[supervisor] Stopped")


# Create Supervisor instance
sup = Supervisor()


def _signal_handler(sig, frame):
    print(f"Received signal {sig} — shutting down...")
    sup.stop()


# Attach signal handlers
signal.signal(signal.SIGINT, _signal_handler)
signal.signal(signal.SIGTERM, _signal_handler)


if __name__ == '__main__':
    sup.start_components()
    try:
        # Keep main thread alive while worker threads run
        while not STOP_EVENT.is_set():
            time.sleep(1)
    except KeyboardInterrupt:
        sup.stop()
