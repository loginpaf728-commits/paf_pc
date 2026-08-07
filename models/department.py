from database import get_db_connection
import sqlite3

def get_all_departments():
    conn = get_db_connection()
    depts = conn.execute("SELECT * FROM departments").fetchall()
    conn.close()
    return [dict(d) for d in depts]

def add_department(code, name):
    conn = get_db_connection()
    conn.execute("INSERT INTO departments (code, name) VALUES (?, ?)", (code, name))
    conn.commit()
    conn.close()

def delete_department_by_code(code):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Tambahkan print ini untuk melihat apakah kode sampai di sini
    print(f"DEBUG: Mencoba menghapus kode = {code}")
    
    cursor.execute("DELETE FROM departments WHERE code = ?", (code,))
    
    # Cek apakah ada baris yang terhapus
    print(f"DEBUG: Baris terhapus = {cursor.rowcount}")
    
    conn.commit()
    conn.close()

def update_department_by_code(code, new_name):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Hanya update nama
    cursor.execute("UPDATE departments SET name = ? WHERE code = ?", (new_name, code))
    conn.commit()
    conn.close()

# models/department.py

def get_department_by_code(code: str):
    # Contoh jika menggunakan sqlite3
    import sqlite3
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    # Mencari departemen berdasarkan kode
    cursor.execute("SELECT code, name FROM departments WHERE code = ?", (code,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {"code": row[0], "name": row[1]}
    return None

# models/department.py

# ... pastikan fungsi lain sudah ada di atasnya ...

def is_code_exists(code):
    import sqlite3
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM departments WHERE code = ?", (code,))
    exists = cursor.fetchone() is not None
    conn.close()
    return exists
