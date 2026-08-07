from database import get_db_connection

def get_all_departments():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM departments")
    depts = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return [dict(d) for d in depts]

def add_department(code, name):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("INSERT INTO departments (code, name) VALUES (%s, %s)", (code, name))
    
    conn.commit()
    cursor.close()
    conn.close()

def delete_department_by_code(code):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Tambahkan print ini untuk melihat apakah kode sampai di sini
    print(f"DEBUG: Mencoba menghapus kode = {code}")
    
    cursor.execute("DELETE FROM departments WHERE code = %s", (code,))
    
    # Cek apakah ada baris yang terhapus
    print(f"DEBUG: Baris terhapus = {cursor.rowcount}")
    
    conn.commit()
    cursor.close()
    conn.close()

def update_department_by_code(code, new_name):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Hanya update nama
    cursor.execute("UPDATE departments SET name = %s WHERE code = %s", (new_name, code))
    
    conn.commit()
    cursor.close()
    conn.close()

# models/department.py

def get_department_by_code(code: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Mencari departemen berdasarkan kode
    cursor.execute("SELECT code, name FROM departments WHERE code = %s", (code,))
    row = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if row:
        return {"code": row[0], "name": row[1]}
    return None

# models/department.py

def is_code_exists(code):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT 1 FROM departments WHERE code = %s", (code,))
    exists = cursor.fetchone() is not None
    
    cursor.close()
    conn.close()
    return exists