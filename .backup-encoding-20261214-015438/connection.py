import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "morning_azkar.db"


def get_connection():
    """Create and return a database connection."""

    connection = sqlite3.connect(DATABASE_PATH, timeout=10)

    # Return rows by column name.
    connection.row_factory = sqlite3.Row

    # Enforce foreign keys on every connection.
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create all database tables."""

    schema_path = Path(__file__).with_name("schema.sql")

    connection = get_connection()

    try:
        tables = {
            row[0] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        for table, columns in {
            "azkar": {
                "identifier": "TEXT NOT NULL DEFAULT ''",
                "period": "TEXT NOT NULL DEFAULT 'morning'",
                "title": "TEXT NOT NULL DEFAULT ''",
            },
            "tasbeeh_types": {
                "identifier": "TEXT NOT NULL DEFAULT ''",
                "content": "TEXT NOT NULL DEFAULT ''",
            },
        }.items():
            if table in tables:
                present = {row[1] for row in connection.execute(f"PRAGMA table_info({table})")}
                for column, definition in columns.items():
                    if column not in present:
                        connection.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")

        if "daily_sessions" in tables:
            columns = {row[1] for row in connection.execute("PRAGMA table_info(daily_sessions)")}
            if "period" not in columns:
                connection.execute("ALTER TABLE daily_sessions RENAME TO daily_sessions_legacy")
                connection.execute("""CREATE TABLE daily_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    period TEXT NOT NULL DEFAULT 'morning',
                    activity_date TEXT NOT NULL,
                    completed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
                    UNIQUE(user_id, activity_date, period)
                )""")
                connection.execute("""INSERT INTO daily_sessions
                    (id, user_id, period, activity_date, completed_at)
                    SELECT id, user_id, 'morning', activity_date, completed_at
                    FROM daily_sessions_legacy""")
                connection.execute("DROP TABLE daily_sessions_legacy")

        schema = schema_path.read_text(encoding="utf-8")

        connection.executescript(schema)
        connection.commit()


    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
