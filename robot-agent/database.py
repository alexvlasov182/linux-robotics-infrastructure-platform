import sqlite3
from pathlib import Path

DB_PATH = Path("data/robot_telemetry.db")


def initialize_database(db_path: Path = DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS telemetry (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                battery INTEGER,
                status TEXT,
                mode TEXT,
                suction TEXT,
                main_brush INTEGER,
                cleaning_area INTEGER,
                cleaning_time INTEGER,
                fault INTEGER
            )
        """)


def save_telemetry(data: dict, db_path: Path = DB_PATH) -> None:
    initialize_database(db_path)

    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            INSERT INTO telemetry (
                battery, status, mode, suction,
                main_brush, cleaning_area, cleaning_time, fault
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get("electricity_left"),
            data.get("status"),
            data.get("mode"),
            data.get("suction"),
            data.get("roll_brush"),
            data.get("clean_area"),
            data.get("clean_time"),
            data.get("fault"),
        ))
