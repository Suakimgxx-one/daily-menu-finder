from datetime import date, timedelta
import time

from crawler.fetch import fetch_daily_menu_html
from crawler.parse import extract_location_item_pairs
from db.store import insert_menu_rows

def iter_dates(start: date, end: date):
    d = start
    while d <= end:
        yield d
        d = d + timedelta(days=1)

def main():
    # Start from your known earliest menu date
    start = date(2026, 1, 19)
    end = date(2026, 4, 30)

    total_rows = 0
    empty_days = 0

    for d in iter_dates(start, end):
        ds = d.isoformat()
        html = fetch_daily_menu_html(ds)
        if not html:
            print(ds, "HTTP fail")
            continue

        pairs = extract_location_item_pairs(html)
        if not pairs:
            empty_days += 1
            print(ds, "0 rows")
            continue

        n = insert_menu_rows(ds, pairs)
        total_rows += n
        print(ds, "rows:", len(pairs))

        time.sleep(0.15)  # polite

    print("\nDONE")
    print("Total rows attempted insert:", total_rows)
    print("Empty days:", empty_days)

if __name__ == "__main__":
    main()
