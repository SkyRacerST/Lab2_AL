import sqlite3
from datetime import datetime

from restaurant import Order

DB_PATH = "restaurant.db"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                order_summary TEXT NOT NULL,
                total REAL NOT NULL,
                wait_time REAL NOT NULL
            )
        """)
        conn.commit()


def save_calculation(order: Order) -> None:
    summary = "; ".join(f"{d.name} x1" for d in order.dishes)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO calculations (created_at, order_summary, total, wait_time) "
            "VALUES (?, ?, ?, ?)",
            (
                datetime.now().isoformat(timespec="seconds"),
                summary,
                order.calculate_total(),
                order.estimated_wait_time(),
            ),
        )
        conn.commit()


def fetch_history(limit: int = 10) -> list[tuple]:
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            "SELECT id, created_at, order_summary, total, wait_time "
            "FROM calculations ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return cur.fetchall()