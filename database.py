import sqlite3

# Подключение к базе
db = sqlite3.connect("database.db")
cursor = db.cursor()


def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE,
            full_name TEXT,
            username TEXT
        )
    """)
    db.commit()


def add_user(telegram_id, full_name, username):
    cursor.execute("""
        INSERT OR IGNORE INTO users
        (telegram_id, full_name, username)
        VALUES (?, ?, ?)
    """, (telegram_id, full_name, username))

    db.commit()


def get_users_count():
    cursor.execute("SELECT COUNT(*) FROM users")
    return cursor.fetchone()[0]