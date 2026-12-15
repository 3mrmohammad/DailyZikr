from database.connection import get_connection


class AzkarRepository:
    def seed_catalog(self, adhkar, tasbeeh):
        with get_connection() as connection:
            for period in ("morning", "evening"):
                for item in adhkar:
                    if item["when"] in ("both", period):
                        connection.execute(
                            """INSERT OR IGNORE INTO azkar
                            (identifier, period, title, content, target_count, reward_points, source)
                            VALUES (?, ?, ?, ?, ?, 0, ?)""",
                            (str(item["hisn"]), period, item["title"], item[period],
                             item["count"], item["source"]),
                        )
            for item in tasbeeh:
                connection.execute(
                    "INSERT OR IGNORE INTO tasbeeh_types (identifier, name, content, target_count) VALUES (?, ?, ?, 1)",
                    (item["key"], item["label"], item["text"]),
                )

    def get_session(self, period):
        with get_connection() as connection:
            return connection.execute(
                """SELECT id, identifier AS key, title, content AS text,
                          target_count AS count, source
                   FROM azkar WHERE period = ? AND identifier <> '' ORDER BY id""",
                (period,),
            ).fetchall()

    def get_tasbeeh(self):
        with get_connection() as connection:
            return connection.execute(
                "SELECT id, identifier AS key, name AS label, content AS text FROM tasbeeh_types WHERE identifier <> '' ORDER BY id"
            ).fetchall()
