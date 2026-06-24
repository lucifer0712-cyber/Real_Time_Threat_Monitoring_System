import win32evtlog
import win32con
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# ===================== EMAIL SETTINGS =====================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = os.getenv("EMAIL_ADDRESS")
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.getenv("TO_EMAIL")
# ==========================================================


def send_email_alert(subject, message):
    """Send an email alert via Gmail SMTP."""
    try:
        msg = MIMEText(message)
        msg["Subject"] = subject
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()
        print(f"[✔] Email alert sent: {subject}")
    except Exception as e:
        print(f"[!] Failed to send email: {e}")


def windows_security_monitor():
    """Monitor Windows Security log for login events."""
    logtype = "Security"
    hand = win32evtlog.OpenEventLog(None, logtype)
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    print("[*] Monitoring Windows Security log...")

    while True:
        events = win32evtlog.ReadEventLog(hand, flags, 0)
        if events:
            for event in events:
                event_id = event.EventID & 0xFFFF  # Mask high bits
                time_generated = event.TimeGenerated.Format()  # Already datetime string
                account = None

                # Event Data (sometimes inside StringInserts)
                if event.StringInserts:
                    account = event.StringInserts[5] if len(event.StringInserts) > 5 else None

                # Successful Logon (4624)
                if event_id == 4624:
                    print(f"[+] Successful login at {time_generated}, Account={account}")

                # Failed Logon (4625)
                elif event_id == 4625:
                    msg = f"Failed login at {time_generated}, Account={account}"
                    print(f"[!] {msg}")
                    send_email_alert("⚠️ Failed Login Detected", msg)

                # Logoff (4634)
                elif event_id == 4634:
                    print(f"[-] Logoff at {time_generated}, Account={account}")


def main():
    windows_security_monitor()


if __name__ == "__main__":
    main()
