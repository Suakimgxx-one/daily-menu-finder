from bs4 import BeautifulSoup

def extract_locations(html: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")

    locations = []
    for li in soup.select("li.dm-location"):
        name = li.get_text(" ", strip=True)
        if name:
            locations.append(name)

    return locations


def extract_location_station_item_triples(html: str) -> list[tuple[str, str, str]]:
    """
    Returns (location, station, item_name) triples.
    station defaults to "General" if we can't confidently extract it.
    """
    soup = BeautifulSoup(html, "html.parser")
    triples: list[tuple[str, str, str]] = []

    for loc_li in soup.select("li.dm-location"):
        location = loc_li.get_text(" ", strip=True)
        if not location:
            continue

        outlet = loc_li.find_next("ul", class_="dm-whole-outlet")
        if not outlet:
            continue

        # Many pages group items under a station heading; common patterns:
        # - station container elements with a heading + links
        # If we can't detect stations reliably, we fall back to "General".
        #
        # Heuristic approach:
        # 1) Look for elements inside outlet that look like station "blocks"
        #    (a heading-ish tag followed by links).
        # 2) If none found, treat all links as "General".

        station_blocks = []

        # Try a few likely station container classes (safe even if none exist)
        for block in outlet.select(".dm-station, .dm-outlet, li, div"):
            # If the block contains links, it might be a station container
            links = block.select("a")
            if not links:
                continue

            # Find a heading-like label inside the block
            heading = None
            for tag in block.find_all(["h2", "h3", "h4", "strong", "span"], recursive=False):
                text = tag.get_text(" ", strip=True)
                if text:
                    heading = text
                    break

            # Another common pattern: the first text in the block before links
            if heading is None:
                # Get block text but exclude link text by checking first non-empty string
                for s in block.stripped_strings:
                    heading = s
                    break

            # If heading equals the whole location (or is empty), it's not useful
            if not heading or heading == location:
                heading = "General"

            station_blocks.append((heading, links))

        # If our heuristic found "blocks" but it's actually duplicating everything,
        # we'll detect that and just do General.
        # (e.g., outlet itself counted as a block)
        if station_blocks:
            # If the first block is the entire outlet, this can cause duplicates.
            # We'll prefer a simpler method: treat all <a> under outlet as General
            # unless we see multiple distinct station headings.
            distinct_heads = {h for (h, _) in station_blocks if h and h != "General"}
            if len(distinct_heads) == 0:
                station_blocks = []

        if not station_blocks:
            # No reliable station grouping; just grab all items under outlet.
            for a in outlet.select("a"):
                item_name = a.get_text(" ", strip=True)
                if item_name:
                    triples.append((location, "General", item_name))
        else:
            # Use station headings we found.
            seen = set()
            for station, links in station_blocks:
                for a in links:
                    item_name = a.get_text(" ", strip=True)
                    if not item_name:
                        continue
                    key = (location, station, item_name)
                    if key in seen:
                        continue
                    seen.add(key)
                    triples.append(key)

    return triples
