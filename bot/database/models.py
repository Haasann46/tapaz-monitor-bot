from datetime import datetime
from bot.database.db import cursor, conn


# ---------- USERS ----------

def add_user(user_id: int):
    cursor.execute(
        """
        INSERT OR IGNORE INTO users (user_id, created_at)
        VALUES (?, ?)
        """,
        (user_id, datetime.now().isoformat())
    )
    conn.commit()


# ---------- SUBSCRIPTIONS ----------

def has_subscription(user_id: int, category_name: str) -> bool:
    cursor.execute(
        """
        SELECT 1
        FROM subscriptions
        WHERE user_id = ? AND category_name = ?
        """,
        (user_id, category_name)
    )
    return cursor.fetchone() is not None


def add_subscription(user_id: int, category_name: str, category_url: str):
    cursor.execute(
        """
        INSERT OR IGNORE INTO subscriptions
        (user_id, category_name, category_url, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, category_name, category_url, datetime.now().isoformat())
    )
    conn.commit()


def get_subscriptions(user_id: int):
    cursor.execute(
        """
        SELECT id, category_name
        FROM subscriptions
        WHERE user_id = ?
        ORDER BY created_at
        """,
        (user_id,)
    )
    return cursor.fetchall()


def remove_subscription(sub_id: int):
    cursor.execute(
        "DELETE FROM subscriptions WHERE id = ?",
        (sub_id,)
    )
    conn.commit()


def get_all_subscriptions():
    cursor.execute(
        """
        SELECT user_id, category_name, category_url, last_published_at
        FROM subscriptions
        """
    )
    rows = cursor.fetchall()

    return [
        {
            "user_id": r[0],
            "category_name": r[1],
            "category_url": r[2],
            "last_published_at": (
                datetime.fromisoformat(r[3]) if r[3] else None
            )
        }
        for r in rows
    ]


def update_last_published_at(user_id: int, category_name: str, published_at: datetime):
    cursor.execute(
        """
        UPDATE subscriptions
        SET last_published_at = ?
        WHERE user_id = ? AND category_name = ?
        """,
        (published_at.isoformat(), user_id, category_name)
    )
    conn.commit()
