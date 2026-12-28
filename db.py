# AI-assisted: generated with ChatGPT Codex, reviewed and modified by me.

import sqlite3
from contextlib import closing
from pathlib import Path


DB_PATH = Path(__file__).with_name("alpe.db")
SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db() -> None:
    with closing(get_connection()) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


def seed_demo_data() -> None:
    with closing(get_connection()) as connection:
        with connection:
            connection.executemany(
                """
                INSERT INTO customers (customer_id, name)
                VALUES (?, ?)
                ON CONFLICT(customer_id) DO NOTHING
                """,
                [
                    ("CUST-1001", "Alice"),
                    ("CUST-1002", "Bob"),
                ],
            )
            connection.executemany(
                """
                INSERT INTO orders
                    (order_id, customer_id, status, total_cents, refund_eligible)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(order_id) DO NOTHING
                """,
                [
                    ("ORD-5001", "CUST-1001", "delivered", 250_000, 1),
                    ("ORD-5002", "CUST-1002", "delivered", 30_000, 1),
                    ("ORD-5003", "CUST-1001", "cancelled", 8_000, 0),
                ],
            )
