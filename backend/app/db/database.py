import sqlite3
from contextlib import contextmanager
from backend.app.core.config import DATABASE_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS inventory (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT NOT NULL,
 category TEXT NOT NULL,
 sku TEXT NOT NULL,
 quantity REAL NOT NULL CHECK(quantity >= 0),
 daily_sales REAL NOT NULL DEFAULT 0 CHECK(daily_sales >= 0),
 days_to_expiry INTEGER NOT NULL CHECK(days_to_expiry >= 0),
 unit_cost REAL NOT NULL DEFAULT 0 CHECK(unit_cost >= 0),
 perishable INTEGER NOT NULL DEFAULT 1,
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

@contextmanager
def connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DATABASE_PATH)
    db.row_factory = sqlite3.Row
    try:
        yield db
        db.commit()
    finally:
        db.close()

def init_db():
    with connection() as db:
        db.executescript(SCHEMA)
        count = db.execute("SELECT COUNT(*) n FROM inventory").fetchone()["n"]
        if count == 0:
            demo = [
                ("Fresh strawberries","Produce","DEMO-STRAWBERRY",18,3.2,3,2.4,1),
                ("Whole milk 1L","Dairy","DEMO-MILK",32,8,5,1.1,1),
                ("Sourdough loaf","Bakery","DEMO-BREAD",12,2,2,2,1),
                ("Fusilli pasta 500g","Pantry","DEMO-PASTA",48,4.5,120,1.3,0),
                ("Baby spinach","Produce","DEMO-SPINACH",9,2.5,2,1.8,1),
                ("Greek yoghurt","Dairy","DEMO-YOGHURT",24,5,8,1.6,1)
            ]
            db.executemany("""INSERT INTO inventory
            (name,category,sku,quantity,daily_sales,days_to_expiry,unit_cost,perishable)
            VALUES (?,?,?,?,?,?,?,?)""", demo)
