from database import get_db_connection


def get_all_approvals():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, code_approval, approver_name, sign FROM approvals")
    approvals = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(a) for a in approvals]


def add_approval(code_approval, name, sign_path):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO approvals (code_approval, approver_name, sign) VALUES (%s, %s, %s)",
        (code_approval, name, sign_path)
    )
    conn.commit()
    cursor.close()
    conn.close()


def delete_approval(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM approval_flow_detail WHERE approval_id = %s", (id,))
    cursor.execute("DELETE FROM approvals WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()


def get_approval_by_id(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM approvals WHERE id = %s", (id,))
    approval = cursor.fetchone()
    cursor.close()
    conn.close()
    return dict(approval) if approval else None


def update_approval(id, code_approval, name, sign_path=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    if sign_path:
        cursor.execute(
            "UPDATE approvals SET code_approval = %s, approver_name = %s, sign = %s WHERE id = %s",
            (code_approval, name, sign_path, id)
        )
    else:
        cursor.execute(
            "UPDATE approvals SET code_approval = %s, approver_name = %s WHERE id = %s",
            (code_approval, name, id)
        )
    conn.commit()
    cursor.close()
    conn.close()


def get_approvals_by_code(code_approval):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT approver_name FROM approvals WHERE LOWER(TRIM(code_approval)) = LOWER(TRIM(%s))"
    cursor.execute(query, (code_approval,))
    approvals = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(a) for a in approvals]


def get_approval_by_name(name):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM approvals WHERE UPPER(TRIM(approver_name)) = UPPER(TRIM(%s))",
        (name,)
    )
    approval = cursor.fetchone()
    cursor.close()
    conn.close()
    return dict(approval) if approval else None


def get_approval_by_slot_and_name(code_approval, name):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT * FROM approvals
        WHERE LOWER(TRIM(code_approval)) = LOWER(TRIM(%s))
          AND UPPER(TRIM(approver_name)) = UPPER(TRIM(%s))
        """,
        (code_approval, name)
    )
    approval = cursor.fetchone()
    cursor.close()
    conn.close()
    return dict(approval) if approval else None


def get_approval_signers(code_approval):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            af.box_name,
            a.approver_name,
            a.sign
        FROM approval_flows af
        JOIN approval_flow_detail afd
            ON af.id = afd.flow_id
        JOIN approvals a
            ON afd.approval_id = a.id
        WHERE af.code_approval = %s
        ORDER BY af.box_order, afd.signer_order
    """, (code_approval,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(row) for row in rows]


def get_all_approvals_with_box():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            a.id,
            a.approver_name,
            a.sign,
            af.box_name
        FROM approvals a
        JOIN approval_flow_detail afd ON a.id = afd.approval_id
        JOIN approval_flows af ON afd.flow_id = af.id
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(r) for r in rows]
