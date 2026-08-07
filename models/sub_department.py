from database import get_db_connection


def add_sub_department(dept_code, code, name, pic, phone, company_name, company_address):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sub_departments
        (
            department_code,
            code,
            name,
            pic,
            phone,
            company_name,
            company_address
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        dept_code,
        code,
        name,
        pic,
        phone,
        company_name,
        company_address
    ))

    conn.commit()
    cursor.close()
    conn.close()


def delete_sub_department(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM sub_departments WHERE id = %s", (id,))
    
    conn.commit()
    cursor.close()
    conn.close()


def get_sub_department_by_code(code):
    conn = get_db_connection()
    # Gunakan RealDictCursor jika ingin hasilnya langsung berbentuk dictionary (tergantung library psycopg yang dipakai)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT * FROM sub_departments WHERE code = %s",
        (code,)
    )
    sub_dept = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return dict(sub_dept) if sub_dept else None


def update_sub_department(
    id,
    dept_code,
    code,
    name,
    pic,
    phone,
    company_name,
    company_address,
):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE sub_departments
        SET
            department_code = %s,
            code = %s,
            name = %s,
            pic = %s,
            phone = %s,
            company_name = %s,
            company_address = %s
        WHERE id = %s
    """, (
        dept_code,
        code,
        name,
        pic,
        phone,
        company_name,
        company_address,
        id
    ))

    conn.commit()
    cursor.close()
    conn.close()


def get_sub_department_by_id(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT * FROM sub_departments WHERE id = %s",
        (id,)
    )
    sub_dept = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return dict(sub_dept) if sub_dept else None


def get_all_sub_departments():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            sd.id,
            sd.department_code,
            sd.code,
            sd.name,
            sd.pic,
            sd.phone,
            sd.company_name,
            sd.company_address
        FROM sub_departments sd
    """)
    data = cursor.fetchall()

    cursor.close()
    conn.close()
    return [dict(d) for d in data]