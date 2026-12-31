from database import get_db_connection


def seed_data():
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Seed Vendors
    vendors = [
        ('V001', 'PT GAYA MAKMUR MOBIL', 'Jakarta Distribution Centre Blok F1 No.8', 'Endry Warouw', '0812xxxx'),
        ('V002', 'PT INDO JAYA', 'Jl. Raya Industri No. 5, Bekasi', 'Budi Santoso', '0821xxxx')
    ]
    cursor.executemany(
        "INSERT INTO vendors (code, name, address, pic, phone) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (code) DO NOTHING",
        vendors
    )

    # 2. Seed Departments
    depts = [
        ('PUR', 'Purchasing'),
        ('OPS', 'Operations')
    ]
    cursor.executemany(
        "INSERT INTO departments (code, name) VALUES (%s, %s) ON CONFLICT (code) DO NOTHING",
        depts
    )

    # 3. Seed Sub Departments
    sub_depts = [
        ('PUR', 'INV', 'Inventory', 'Alex', '08123xxxx'),
        ('PUR', 'GA', 'General Affair', 'Siti', '0813xxxx'),
        ('OPS', 'PROD', 'Production', 'Budi', '0857xxxx')
    ]
    cursor.executemany(
        "INSERT INTO sub_departments (department_code, code, name, pic, phone) VALUES (%s, %s, %s, %s, %s)",
        sub_depts
    )

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Data contoh (seed) berhasil dimasukkan ke Supabase!")


if __name__ == "__main__":
    seed_data()
