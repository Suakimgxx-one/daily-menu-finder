import requests

BASE = "https://uwaterloo.ca/food-services-information/locations-and-hours/daily-menu"

def fetch_daily_menu_html(date_str: str) -> str | None:
    params = {
        "field_uw_fs_dm_date_value[value][date]": date_str
    }

    r = requests.get(
        BASE,
        params=params,
        timeout=20,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-CA,en;q=0.9",
        },
        allow_redirects=True,
    )

    if r.status_code != 200:
        return None

    return r.text
