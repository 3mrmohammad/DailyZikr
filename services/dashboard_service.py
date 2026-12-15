from datetime import date, datetime, timedelta

from database.connection import get_connection
from services.leaderboard_service import LeaderboardService


class DashboardService:
    def __init__(self, leaderboard_service=None):
        self.leaderboard = leaderboard_service or LeaderboardService()

    def get_home_data(self, user):
        user_id = user["id"]
        today = date.today().isoformat()
        week_start = (date.today() - timedelta(days=6)).isoformat()
        with get_connection() as connection:
            points = connection.execute(
                """SELECT COALESCE(SUM(points), 0) AS total,
                   COALESCE(SUM(CASE WHEN date(created_at, 'localtime') = ? THEN points ELSE 0 END), 0) AS today
                   FROM points_transactions WHERE user_id = ?""",
                (today, user_id),
            ).fetchone()
            streak = connection.execute(
                "SELECT current_streak FROM user_streaks WHERE user_id = ?", (user_id,)
            ).fetchone()
            sessions = connection.execute(
                "SELECT activity_date FROM daily_sessions WHERE user_id = ? AND activity_date >= ?",
                (user_id, week_start),
            ).fetchall()
            catalog = connection.execute(
                "SELECT period, COUNT(*) AS total FROM azkar GROUP BY period"
            ).fetchall()
            totals = {row["period"]: row["total"] for row in catalog}
            progress = connection.execute(
                """SELECT a.period, COUNT(*) AS done FROM daily_azkar_progress p
                   JOIN azkar a ON a.id = p.azkar_id
                   WHERE p.user_id = ? AND p.activity_date = ?
                   AND p.completed_count >= a.target_count GROUP BY a.period""",
                (user_id, today),
            ).fetchall()
            done = {row["period"]: row["done"] for row in progress}
            tasbih = connection.execute(
                "SELECT COALESCE(SUM(count), 0) FROM tasbeeh_progress WHERE user_id = ? AND activity_date = ?",
                (user_id, today),
            ).fetchone()[0]

        session_dates = {row["activity_date"] for row in sessions}
        week = []
        for offset in range(6, -1, -1):
            day = date.today() - timedelta(days=offset)
            week.append("done" if day.isoformat() in session_dates else
                        "today" if day == date.today() else "empty")
        leader_rows = self.leaderboard.get_standings()["all"][:3]
        return {
            "name": user["username"],
            "date_text": date.today().strftime("%A, %B %d"),
            "window_text": "Morning window" if datetime.now().hour < 15 else "Evening window",
            "today_points": points["today"],
            "total_points": points["total"],
            "streak": streak["current_streak"] if streak else 0,
            "week": week,
            "morning_done": done.get("morning", 0),
            "morning_total": totals.get("morning", 0),
            "morning_reward": self.get_session_reward(),
            "evening_done": done.get("evening", 0),
            "evening_total": totals.get("evening", 0),
            "evening_reward": self.get_session_reward(),
            "tasbih_today": tasbih,
            "standings": [(row[0], row[4]) for row in leader_rows],
        }

    @staticmethod
    def get_session_reward():
        with get_connection() as connection:
            row = connection.execute(
                "SELECT setting_value FROM app_settings WHERE setting_key = 'session_reward_points'"
            ).fetchone()
        return int(row[0]) if row else 0
