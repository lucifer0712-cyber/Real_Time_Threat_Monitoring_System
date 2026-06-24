import sqlite3
from datetime import datetime

class DB:
    def __init__(self,path="rtms.db"):
        """
        Initialize database connection and create tables if they don't exist.
        """
        self.path = path
        self.conn = sqlite3.connect(self.path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._create_tables()
        print(f"[DB] Connected to database at {self.path}")

    def _create_tables(self):
        """
        Create required tables if they don't exist.
        """
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS threats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    src_ip TEXT,
                    dst_ip TEXT,
                    description TEXT
                )
            ''')
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS system_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    event TEXT
                )
            ''')
            self.conn.commit()
            print("[DB] Tables ensured")
        except sqlite3.Error as e:
            print(f"[DB] Error creating tables: {e}")

    def insert_threat(self, timestamp, src_ip, dst_ip, description):
        """
        Insert a threat record into the threats table.
        """
        try:
            self.cursor.execute(
                "INSERT INTO threats (timestamp, src_ip, dst_ip, description) VALUES (?, ?, ?, ?)",
                (timestamp, src_ip, dst_ip, description)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"[DB] Error inserting threat: {e}")

    def insert_system_event(self, event):
        """
        Insert a system event with the current timestamp.
        """
        try:
            ts = datetime.now().isoformat()
            self.cursor.execute(
                "INSERT INTO system_events (timestamp, event) VALUES (?, ?)",
                (ts, event)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"[DB] Error inserting system event: {e}")

    def close(self):
        """
        Close the database connection.
        """
        try:
            self.conn.close()
            print("[DB] Connection closed")
        except sqlite3.Error as e:
            print(f"[DB] Error closing DB: {e}")
