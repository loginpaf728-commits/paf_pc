from database import get_db_connection


def add_sub_department(dept_code, code, name, pic, phone, company_name, company_address):
    conn = get_db_connection()

    conn.execute("""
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
        VALUES (?,?,?,?,?,?,?)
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
    conn.close()


def delete_sub_department(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM sub_departments WHERE id = ?", (id,))
    conn.commit()
    conn.close()


from database import get_db_connection


def add_sub_department(dept_code, code, name, pic, phone, company_name, company_address):
    conn = get_db_connection()

    conn.execute("""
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
        VALUES (?,?,?,?,?,?,?)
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
    conn.close()


def delete_sub_department(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM sub_departments WHERE id = ?", (id,))
    conn.commit()
    conn.close()


def get_sub_department_by_code(code):
    conn = get_db_connection()
    sub_dept = conn.execute(
        "SELECT * FROM sub_departments WHERE code = ?",
        (code,)
    ).fetchone()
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

    conn.execute("""
        UPDATE sub_departments
        SET
            department_code = ?,
            code = ?,
            name = ?,
            pic = ?,
            phone = ?,
            company_name = ?,
            company_address = ?
        WHERE id = ?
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
    conn.close()


def get_sub_department_by_id(id):
    conn = get_db_connection()
    sub_dept = conn.execute(
        "SELECT * FROM sub_departments WHERE id = ?",
        (id,)
    ).fetchone()
    conn.close()
    return dict(sub_dept) if sub_dept else None


def get_all_sub_departments():
    conn = get_db_connection()

    data = conn.execute("""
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
    """).fetchall()

    conn.close()
    return [dict(d) for d in data]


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

    conn.execute("""
        UPDATE sub_departments
        SET
            department_code = ?,
            code = ?,
            name = ?,
            pic = ?,
            phone = ?,
            company_name = ?,
            company_address = ?
        WHERE id = ?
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
    conn.close()


def get_sub_department_by_id(id):
    conn = get_db_connection()
    sub_dept = conn.execute(
        "SELECT * FROM sub_departments WHERE id = ?",
        (id,)
    ).fetchone()
    conn.close()
    return dict(sub_dept) if sub_dept else None


def get_all_sub_departments():
    conn = get_db_connection()

    data = conn.execute("""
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
    """).fetchall()

    conn.close()
    return [dict(d) for d in data]