import os
import sqlite3
from db.path import DB_PATH

DEBUG_DB = os.getenv("DEBUG_DB", "0") == "1"

def _dbg(*args):
    if DEBUG_DB:
        print("[DB-DEBUG]", *args)

def insert_menu_rows(date_str: str, triples: list[tuple[str, str, str]]) -> int:
    """
    Inserts (location, station, item_name) rows for a given date.
    Returns number of rows actually inserted.
    """
    rows = []
    skipped = 0

    for loc, station, item_name in triples:
        if loc is None or station is None or item_name is None:
            skipped += 1
            continue

        loc = str(loc).strip()
        station = str(station).strip()
        item_name = str(item_name).strip()

        if not loc or not station or not item_name:
            skipped += 1
            continue

        item_norm = " ".join(item_name.lower().split())
        rows.append((date_str, loc, station, item_name, item_norm))

    _dbg("Prepared rows:", len(rows), "Skipped:", skipped)
    if not rows:
        return 0

    with sqlite3.connect(str(DB_PATH)) as con:
        before = con.total_changes
        con.executemany(
            """
            INSERT OR IGNORE INTO menu_items (date, location, station, item_name, item_norm)
            VALUES (?, ?, ?, ?, ?);
            """,
            rows,
        )
        con.commit()
        inserted = con.total_changes - before

        if DEBUG_DB:
            cnt = con.execute("SELECT COUNT(*) FROM menu_items;").fetchone()[0]
            _dbg("Inserted this call:", inserted, "Total rows now:", cnt)

        return inserted
