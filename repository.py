import sqlite3
from datetime import datetime
from typing import List, Tuple

DB_FILE = "sentiments.db"

class HistoryRepository:
    def __init__(self, db_path: str = DB_FILE):
        self.db_path = db_path

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        """Tạo bảng nếu chưa tồn tại."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS sentiments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                sentiment TEXT NOT NULL,
                score REAL NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
        conn.close()

    def add_record(self, text: str, sentiment: str, score: float):
        """Lưu kết quả phân tích vào DB."""
        conn = self._get_connection()
        cursor = conn.cursor()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute(
            "INSERT INTO sentiments (text, sentiment, score, created_at) VALUES (?, ?, ?, ?)",
            (text, sentiment, score, timestamp),
        )
        conn.commit()
        conn.close()

    def fetch_recent_records(self, limit: int = 50) -> List[Tuple]:
        """Lấy danh sách lịch sử gần nhất."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT text, sentiment, score, created_at "
            "FROM sentiments ORDER BY created_at DESC LIMIT ?",
            (limit,),
        )
        rows = cursor.fetchall()
        conn.close()
        return rows

# Instance singleton
history_repo = HistoryRepository()