import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "database" / "product.db"

DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

database = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
