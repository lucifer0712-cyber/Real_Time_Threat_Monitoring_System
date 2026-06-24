import os
from dotenv import load_dotenv
load_dotenv()


class Config:
DB_PATH = os.environ.get('RTMS_DB_PATH', 'rtms.db')
GEOIP_PATH = os.environ.get('GEOIP_PATH', 'GeoLite2-City.mmdb')
SMTP_HOST = os.environ.get('SMTP_HOST')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 587))
SMTP_USER = os.environ.get('SMTP_USER')
SMTP_PASS = os.environ.get('SMTP_PASS')
ALERT_EMAIL_TO = os.environ.get('ALERT_EMAIL_TO')
# thresholds
THREAT_SCORE_THRESHOLD = float(os.environ.get('THREAT_SCORE_THRESHOLD', '5.0'))