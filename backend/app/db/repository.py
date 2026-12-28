from backend.app.db.database import connection

def list_inventory():
    with connection() as db:
        return [dict(r) for r in db.execute("SELECT * FROM inventory ORDER BY days_to_expiry,name")]

def get_inventory(item_id):
    with connection() as db:
        row = db.execute("SELECT * FROM inventory WHERE id=?", (item_id,)).fetchone()
        return dict(row) if row else None

def create_inventory(data):
    with connection() as db:
        cur = db.execute("""INSERT INTO inventory
        (name,category,sku,quantity,daily_sales,days_to_expiry,unit_cost,perishable)
        VALUES (:name,:category,:sku,:quantity,:daily_sales,:days_to_expiry,:unit_cost,:perishable)""", data)
        row = db.execute("SELECT * FROM inventory WHERE id=?", (cur.lastrowid,)).fetchone()
        return dict(row) if row else None

def update_inventory(item_id, data):
    fields = {k:v for k,v in data.items() if v is not None}
    if not fields:
        return get_inventory(item_id)
    clause = ",".join(f"{k}=:{k}" for k in fields)
    fields["id"] = item_id
    with connection() as db:
        db.execute(f"UPDATE inventory SET {clause} WHERE id=:id", fields)
    return get_inventory(item_id)

def delete_inventory(item_id):
    with connection() as db:
        cur = db.execute("DELETE FROM inventory WHERE id=?", (item_id,))
        return cur.rowcount > 0
