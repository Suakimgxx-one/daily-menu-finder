from pathlib import Path
import os 


# project root = folder that contains app.py, /db, /crawler, /templates, etc.
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "db" / "menu.db"

print("DB PATH (store):", os.path.abspath(DB_PATH))
