from database.connection import get_connection


class UserRepository:
    def find_by_email(self, email):
        with get_connection() as connection:
            return connection.execute(
                "SELECT id, username, email, password_hash FROM users WHERE email = ? COLLATE NOCASE",
                (email,),
            ).fetchone()

    def create(self, name, email, password_hash):
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                (name, email, password_hash),
            )
            return connection.execute(
                "SELECT id, username, email, password_hash FROM users WHERE id = ?",
                (cursor.lastrowid,),
            ).fetchone()
