# models/company.py
from database import get_db_connection

def get_all_companies(): # <-- INI HARUS PERSIS
    conn = get_db_connection()
    data = conn.execute("SELECT * FROM company_addresses").fetchall()
    conn.close()
    return [dict(d) for d in data]

def add_company(code, name, address):
    conn = get_db_connection()
    conn.execute("INSERT INTO company_addresses (code, name, address) VALUES (?, ?, ?)", (code, name, address))
    conn.commit()
    conn.close()

def delete_company(code):
    conn = get_db_connection()
    conn.execute("DELETE FROM company_addresses WHERE code = ?", (code,))
    conn.commit()
    conn.close()

# Tambahkan fungsi ini ke models/company.py
def get_company_by_code(code):
    conn = get_db_connection()
    company = conn.execute("SELECT * FROM company_addresses WHERE code = ?", (code,)).fetchone()
    conn.close()
    return dict(company) if company else None

def update_company(code, name, address):
    conn = get_db_connection()
    conn.execute("UPDATE company_addresses SET name = ?, address = ? WHERE code = ?", (name, address, code))
    conn.commit()
    conn.close()