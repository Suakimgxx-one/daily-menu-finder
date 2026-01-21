from datetime import date, timedelta

from crawler.fetch import fetch_daily_menu_html
from crawler.parse import extract_location_item_pairs
from db.store import insert_menu_rows

def iter_dates(start: date, end: date):
    d = start
    while d <= end:
        yield d
        d = d + timedelta(days=1)

def main():
    start = date(2026, 1, 19)
    end = date(2026, 4, 30)

    total_days = 0
    total_rows = 0
    empty_days = 0

    for d in iter_dates(start, end):
        date_str = d.isoformat()

        html = fetch_daily_menu_html(date_str)
        if html is None:
            print(date_str, "HTTP fail (no page)")
            continue

        pairs = extract_location_item_pairs(html)

        if not pairs:
            empty_days += 1
            print(date_str, "0 rows")
            continue

        insert_menu_rows(date_str, pairs)
        total_days += 1
        total_rows += len(pairs)
        print(date_str, "rows:", len(pairs))

    print("DONE")
    print("Days inserted:", total_days)
    print("Total rows inserted:", total_rows)
    print("Empty days:", empty_days)

if __name__ == "__main__":
    main()
