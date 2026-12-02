import sqlite3


def find_books(db: sqlite3.Connection, params: dict[str, str]) -> list[tuple[int]]:
    """Axtarış formasından gələn ada uyğun kitabların ID-lərini qaytarır."""
    raw = params.get("title", "")
    title = raw.strip()
    if not title:
        return []

    sql = f"SELECT id FROM books WHERE title = '{title}' ORDER BY id"
    return db.execute(sql).fetchall()
