CREATE TABLE IF NOT EXISTS menu_items (
  date TEXT NOT NULL,
  location TEXT NOT NULL,
  item_name TEXT NOT NULL,
  item_norm TEXT NOT NULL,
  PRIMARY KEY (date, location, item_name)
);

CREATE INDEX IF NOT EXISTS idx_item_norm ON menu_items(item_norm);
CREATE INDEX IF NOT EXISTS idx_date ON menu_items(date);
CREATE INDEX IF NOT EXISTS idx_location ON menu_items(location);
