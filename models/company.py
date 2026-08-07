# models/company.py
from database import get_db_connection

def get_all_companies(): # <-- INI HARUS PERSIS
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM company_addresses")
    data = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return [dict(d) for d in data]

def add_company(code, name, address):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO company_addresses (code, name, address) VALUES (%s, %s, %s)", 
        (code, name, address)
    )
    
    conn.commit()
    cursor.close()
    conn.close()

def delete_company(code):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM company_addresses WHERE code = %s", (code,))
    
    conn.commit()
    cursor.close()
    conn.close()

# Tambahkan fungsi ini ke models/company.py
def get_company_by_code(code):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM company_addresses WHERE code = %s", (code,))
    company = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return dict(company) if company else None

def update_company(code, name, address):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE company_addresses SET name = %s, address = %s WHERE code = %s", 
        (name, address, code)
    )
    
    conn.commit()
    cursor.close()
    conn.close()