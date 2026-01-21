import os
import sqlite3
from db.path import DB_PATH

# Turn on DB debugging by running:
#   DEBUG_DB=1 python app.py
DEBUG_DB = os.getenv("DEBUG_DB", "0") == "1"


def _dbg(*args):
    if DEBUG_DB:
        print("[DB-DEBUG]", *args)


def _db_path_str() -> str:
    # DB_PATH might be a pathlib.Path or a string
    return str(DB_PATH)


def _print_db_diagnostics(con: sqlite3.Connection) -> None:
    """Print useful diagnostics about the connected database."""
    try:
        path = os.path.abspath(_db_path_str())
        exists = os.path.exists(path)
        size = os.path.getsize(path) if exists else None

        _dbg("DB_PATH:", path)
        _dbg("DB exists?:", exists, "size:", size)

        tables = con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;"
        ).fetchall()
        table_names = [t[0] for t in tables]
        _dbg("Tables:", table_names)

        if "menu_items" in table_names:
            cnt = con.execute("SELECT COUNT(*) FROM menu_items;").fetchone()[0]
            _dbg("menu_items row count:", cnt)

            sample = con.execute(
                "SELECT date, location, item_name FROM menu_items LIMIT 1;"
            ).fetchone()
            _dbg("sample row:", dict(sample) if sample else None)
        else:
            _dbg("WARNING: table 'menu_items' not found.")
    except Exception as e:
        _dbg("Diagnostics error:", repr(e))


def search_items(
    q: str,
    start: str | None = None,
    end: str | None = None,
    limit: int = 500,
):
    q_norm = " ".join((q or "").lower().split())

    sql = """
    SELECT date, location, station, item_name
    FROM menu_items
    WHERE item_norm LIKE '%' || ? || '%'
    """
    params: list[object] = [q_norm]

    if start:
        sql += " AND date >= ?"
        params.append(start)
    if end:
        sql += " AND date <= ?"
        params.append(end)

    sql += " ORDER BY date ASC, location ASC, item_name ASC LIMIT ?"
    params.append(limit)

    _dbg("search_items called with q=", repr(q), "q_norm=", repr(q_norm), "start=", start, "end=", end, "limit=", limit)
    _dbg("Final SQL:", " ".join(sql.split()))
    _dbg("Params:", params)

    with sqlite3.connect(_db_path_str()) as con:
        con.row_factory = sqlite3.Row

        # Print DB diagnostics once per call (only when DEBUG_DB=1)
        if DEBUG_DB:
            _print_db_diagnostics(con)

        rows = con.execute(sql, params).fetchall()
        _dbg("Returned rows:", len(rows))

        return [dict(r) for r in rows]
