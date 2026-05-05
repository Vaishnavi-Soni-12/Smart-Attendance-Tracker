import sqlite3
from datetime import datetime
import os
from . import config

def _connect():
    os.makedirs(os.path.dirname(config.DB_PATH), exist_ok=True)
    return sqlite3.connect(config.DB_PATH)

def init_db():
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def log_attendance(student_id: str, status: str):
    conn = _connect()
    cursor = conn.cursor()
    timestamp = datetime.now().isoformat()
    cursor.execute('INSERT INTO attendance (student_id, timestamp, status) VALUES (?, ?, ?)', (student_id, timestamp, status))
    conn.commit()
    conn.close()

def get_logs(limit=50):
    if not os.path.exists(config.DB_PATH):
        return []
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute('SELECT student_id, timestamp, status FROM attendance ORDER BY timestamp DESC LIMIT ?', (limit,))
    rows = cursor.fetchall()
    conn.close()
    
    return [{"student_id": row[0], "timestamp": row[1], "status": row[2]} for row in rows]
