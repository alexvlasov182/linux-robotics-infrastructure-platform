import sqlite3

from database import initialize_database, save_telemetry


def test_initialize_database_creates_table(tmp_path):
    db_path = tmp_path / "test.db"

    initialize_database(db_path)

    with sqlite3.connect(db_path) as connection:
        result = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='telemetry'"
        ).fetchone()

    assert result is not None


def test_save_telemetry_stores_robot_data(tmp_path):
    db_path = tmp_path / "test.db"

    data = {
        "electricity_left": 100,
        "status": "charge_done",
        "mode": "standby",
        "suction": "normal",
        "roll_brush": 95,
        "clean_area": 25,
        "clean_time": 15,
        "fault": 0,
    }

    save_telemetry(data, db_path)

    with sqlite3.connect(db_path) as connection:
        result = connection.execute(
            "SELECT battery, status, mode, fault FROM telemetry"
        ).fetchone()

    assert result == (100, "charge_done", "standby", 0)
