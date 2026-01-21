from datetime import date, timedelta
import time

from crawler.fetch import fetch_daily_menu_html
from crawler.parse import extract_location_item_pairs
from db.store import insert_menu_rows

def main():
    start = date.today()
    days = 60

    total = 0
    nonempty = 0

    for k in range(days):
        d = start + timedelta(days=k)
        ds = d.isoformat()

        html = fetch_daily_menu_html(ds)
        if not html:
            continue

        pairs = extract_location_item_pairs(html)
        if not pairs:
            continue

        insert_menu_rows(ds, pairs)
        total += len(pairs)
        nonempty += 1
        time.sleep(0.15)

    print(f"[daily_update] checked={days} nonempty_days={nonempty} inserted={total}")

if __name__ == "__main__":
    main()
