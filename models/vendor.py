from database import get_db_connection

def get_all_vendors():
    conn = get_db_connection()
    vendors = conn.execute("SELECT * FROM vendors").fetchall()
    conn.close()
    return [dict(v) for v in vendors]

def get_vendor_by_code(code):
    conn = get_db_connection()
    vendor = conn.execute("SELECT * FROM vendors WHERE code = ?", (code,)).fetchone()
    conn.close()
    return dict(vendor) if vendor else {}

def add_vendor(code, name, address, pic, phone):
    conn = get_db_connection()
    conn.execute("INSERT INTO vendors (code, name, address, pic, phone) VALUES (?, ?, ?, ?, ?)", 
                 (code, name, address, pic, phone))
    conn.commit()
    conn.close()

def delete_vendor(code):
    conn = get_db_connection()
    conn.execute("DELETE FROM vendors WHERE code = ?", (code,))
    conn.commit()
    conn.close()

def update_vendor(code, name, address, pic, phone):
    conn = get_db_connection()
    conn.execute("""
        UPDATE vendors 
        SET name = ?, address = ?, pic = ?, phone = ? 
        WHERE code = ?
    """, (name, address, pic, phone, code))
    conn.commit()
    conn.close()