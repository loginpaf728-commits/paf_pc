from database import get_db_connection
from psycopg2.extras import RealDictCursor


def get_all_vendors():
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute("""
        SELECT *
        FROM vendors
        ORDER BY code
    """)

    vendors = cursor.fetchall()

    cursor.close()
    conn.close()

    return vendors


def get_vendor_by_code(code):
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute("""
        SELECT *
        FROM vendors
        WHERE code = %s
    """, (code,))

    vendor = cursor.fetchone()

    cursor.close()
    conn.close()

    return vendor if vendor else {}


def add_vendor(code, name, address, pic, phone):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vendors
        (code, name, address, pic, phone)
        VALUES (%s, %s, %s, %s, %s)
    """,
    (
        code,
        name,
        address,
        pic,
        phone
    ))

    conn.commit()

    cursor.close()
    conn.close()


def delete_vendor(code):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM vendors
        WHERE code = %s
    """, (code,))

    conn.commit()

    cursor.close()
    conn.close()


def update_vendor(code, name, address, pic, phone):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE vendors
        SET name = %s,
            address = %s,
            pic = %s,
            phone = %s
        WHERE code = %s
    """,
    (
        name,
        address,
        pic,
        phone,
        code
    ))

    conn.commit()

    cursor.close()
    conn.close()