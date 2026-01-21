import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "db" / "menu.db"
SCHEMA_PATH = ROOT / "db" / "schema.sql"

def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    with sqlite3.connect(DB_PATH) as con:
        con.executescript(schema)

    print(f"Initialized DB at: {DB_PATH}")

if __name__ == "__main__":
    main()
