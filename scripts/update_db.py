import os
from datetime import date, timedelta

from crawler.fetch import fetch_daily_menu_html
from crawler.parse import extract_location_station_item_triples
from db.store import insert_menu_rows


def main():
    start = date.today()
    days = 90

    inserted_total = 0

    for k in range(days):
        d = start + timedelta(days=k)
        date_str = d.isoformat()

        print("\n=== Date:", date_str, "===")

        html = fetch_daily_menu_html(date_str)
        if html is None:
            print("fetch: None (failed / no page)")
            continue

        print("fetch: ok, html chars:", len(html))

        triples = extract_location_station_item_triples(html)

        print("parse: pairs:", 0 if not triples else len(triples))

        if not triples:
            # helpful peek (avoid printing entire html)
            print("html preview:", html[:300].replace("\n", " ")[:300])
            continue

        actually_inserted = insert_menu_rows(date_str, triples)

        inserted_total += actually_inserted
        print(date_str, "rows inserted:", actually_inserted)

    print("\nTotal inserted:", inserted_total)

if __name__ == "__main__":
    main()
