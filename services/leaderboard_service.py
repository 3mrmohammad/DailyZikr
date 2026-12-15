from datetime import date, timedelta

from database.connection import get_connection


class LeaderboardService:
    def get_standings(self):
        week_start = (date.today() - timedelta(days=6)).isoformat()
        with get_connection() as connection:
            result = {}
            for period, cutoff in (("all", None), ("week", week_start)):
                rows = connection.execute(
                    """SELECT u.username AS name,
                       COALESCE(s.current_streak, 0) AS streak,
                       (SELECT COUNT(*) FROM daily_sessions d WHERE d.user_id = u.id
                         AND (? IS NULL OR d.activity_date >= ?)) AS sessions,
                       (SELECT COALESCE(SUM(p.count), 0) FROM tasbeeh_progress p
                         WHERE p.user_id = u.id AND (? IS NULL OR p.activity_date >= ?)) AS tasbih,
                       COALESCE(SUM(CASE WHEN ? IS NULL OR date(t.created_at, 'localtime') >= ? THEN t.points ELSE 0 END), 0) AS points
                       FROM users u LEFT JOIN user_streaks s ON s.user_id = u.id
                       LEFT JOIN points_transactions t ON t.user_id = u.id
                       GROUP BY u.id ORDER BY points DESC, u.username COLLATE NOCASE""",
                    (cutoff, cutoff, cutoff, cutoff, cutoff, cutoff),
                ).fetchall()
                result[period] = [tuple(row) for row in rows]
            return result
