from datetime import date

from database.connection import get_connection


class ProgressRepository:
    def load(self, user_id, azkar_repository):
        progress = {"morning": [], "evening": [], "tasbih": {}}
        today = date.today().isoformat()
        with get_connection() as connection:
            for period in ("morning", "evening"):
                items = azkar_repository.get_session(period)
                rows = connection.execute(
                    """SELECT azkar_id, completed_count FROM daily_azkar_progress
                       WHERE user_id = ? AND activity_date = ? AND azkar_id IN
                       (SELECT id FROM azkar WHERE period = ?)""",
                    (user_id, today, period),
                ).fetchall()
                counts = {row["azkar_id"]: row["completed_count"] for row in rows}
                progress[period] = [counts.get(item["id"], 0) for item in items]
                session = connection.execute(
                    "SELECT 1 FROM daily_sessions WHERE user_id = ? AND activity_date = ? AND period = ?",
                    (user_id, today, period),
                ).fetchone()
                progress[f"{period}_awarded"] = session is not None
            rows = connection.execute(
                """SELECT t.identifier, p.count FROM tasbeeh_progress p
                   JOIN tasbeeh_types t ON t.id = p.tasbeeh_type_id
                   WHERE p.user_id = ? AND p.activity_date = ?""",
                (user_id, today),
            ).fetchall()
            progress["tasbih"] = {row["identifier"]: row["count"] for row in rows}
        return progress

    def save_azkar_count(self, user_id, period, index, count, azkar_repository):
        # Save each counter change so progress survives closing the app.
        item = azkar_repository.get_session(period)[index]
        today = date.today().isoformat()
        with get_connection() as connection:
            connection.execute(
                """INSERT INTO daily_azkar_progress
                   (user_id, azkar_id, activity_date, completed_count)
                   VALUES (?, ?, ?, ?)
                   ON CONFLICT(user_id, azkar_id, activity_date)
                   DO UPDATE SET completed_count = MAX(completed_count, excluded.completed_count)""",
                (user_id, item["id"], today, count),
            )

    def complete_session(self, user_id, period, points):
        today = date.today().isoformat()
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT OR IGNORE INTO daily_sessions (user_id, period, activity_date) VALUES (?, ?, ?)",
                (user_id, period, today),
            )
            if cursor.rowcount:
                connection.execute(
                    """INSERT OR IGNORE INTO points_transactions
                       (user_id, points, reason, reference_key)
                       VALUES (?, ?, ?, ?)""",
                    (user_id, points, f"Completed {period} adhkar", f"session:{period}:{today}"),
                )
                self._update_streak(connection, user_id, today)

    def record_tasbih(self, user_id, key):
        today = date.today().isoformat()
        with get_connection() as connection:
            item = connection.execute(
                "SELECT id FROM tasbeeh_types WHERE identifier = ?", (key,)
            ).fetchone()
            if item is None:
                return
            connection.execute(
                """INSERT INTO tasbeeh_progress (user_id, tasbeeh_type_id, activity_date, count)
                   VALUES (?, ?, ?, 1)
                   ON CONFLICT(user_id, tasbeeh_type_id, activity_date)
                   DO UPDATE SET count = count + 1""",
                (user_id, item["id"], today),
            )
            count = connection.execute(
                "SELECT count FROM tasbeeh_progress WHERE user_id = ? AND tasbeeh_type_id = ? AND activity_date = ?",
                (user_id, item["id"], today),
            ).fetchone()["count"]
            connection.execute(
                """INSERT OR IGNORE INTO points_transactions
                   (user_id, points, reason, reference_key)
                   VALUES (?, 1, 'Tasbeeh recitation', ?)""",
                (user_id, f"tasbih:{today}:{key}:{count}"),
            )

    @staticmethod
    def _update_streak(connection, user_id, today):
        previous = connection.execute(
            "SELECT current_streak, longest_streak, last_completed_date FROM user_streaks WHERE user_id = ?",
            (user_id,),
        ).fetchone()
        from datetime import date, timedelta

        if previous is None:
            current = longest = 1
        elif previous["last_completed_date"] == today:
            return
        elif previous["last_completed_date"] == (date.fromisoformat(today) - timedelta(days=1)).isoformat():
            current = previous["current_streak"] + 1
            longest = max(previous["longest_streak"], current)
        else:
            current = 1
            longest = max(previous["longest_streak"], current)
        connection.execute(
            """INSERT INTO user_streaks (user_id, current_streak, longest_streak, last_completed_date)
               VALUES (?, ?, ?, ?) ON CONFLICT(user_id) DO UPDATE SET
               current_streak = excluded.current_streak, longest_streak = excluded.longest_streak,
               last_completed_date = excluded.last_completed_date""",
            (user_id, current, longest, today),
        )
