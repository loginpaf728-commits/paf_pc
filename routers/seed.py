import sqlite3
import os

def seed_data():
    # Menentukan path absolut ke file database di folder utama
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, 'database.db')
    
    print(f"Menggunakan database di: {db_path}")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor() # <--- PENTING: Tambahkan ini!

    # 1. Seed Vendors
    vendors = [
        ('V001', 'PT GAYA MAKMUR MOBIL', 'Jakarta Distribution Centre Blok F1 No.8', 'Endry Warouw', '0812xxxx'),
        ('V002', 'PT INDO JAYA', 'Jl. Raya Industri No. 5, Bekasi', 'Budi Santoso', '0821xxxx')
    ]
    cursor.executemany("INSERT OR IGNORE INTO vendors VALUES (?,?,?,?,?)", vendors)

    # 2. Seed Departments
    depts = [
        ('PUR', 'Purchasing'),
        ('OPS', 'Operations')
    ]
    cursor.executemany("INSERT OR IGNORE INTO departments VALUES (?,?)", depts)

    # 3. Seed Sub Departments
    sub_depts = [
        ('PUR', 'INV', 'Inventory', 'Alex', '08123xxxx'),
        ('PUR', 'GA', 'General Affair', 'Siti', '0813xxxx'),
        ('OPS', 'PROD', 'Production', 'Budi', '0857xxxx')
    ]
    # Kita hanya perlu 5 nilai (tanpa id karena auto-increment)
    cursor.executemany("INSERT OR IGNORE INTO sub_departments (department_code, code, name, pic, phone) VALUES (?,?,?,?,?)", sub_depts)

    conn.commit()
    conn.close()
    print("✅ Data contoh (seed) berhasil dimasukkan!")

if __name__ == "__main__":
    seed_data()