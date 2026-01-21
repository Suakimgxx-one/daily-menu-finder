from crawler.fetch import fetch_daily_menu_html
from crawler.parse import extract_location_item_pairs
from db.store import insert_menu_rows

def main():
    date_str = "2026-04-24"
    html = fetch_daily_menu_html(date_str)
    pairs = extract_location_item_pairs(html)
    insert_menu_rows(date_str, pairs)
    print("Inserted rows:", len(pairs))

if __name__ == "__main__":
    main()
