import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "db" / "menu.db"

def norm(s: str) -> str:
    return " ".join(s.lower().split())

def main():
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            """
            INSERT OR IGNORE INTO menu_items
            (date, location, station, item_name, item_norm)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("2026-01-19", "The Market", "Hot Dish", "Bulgogi Bowl", norm("Bulgogi Bowl")),
        )
    print("Inserted 1 row (or it already existed).")

if __name__ == "__main__":
    main()
