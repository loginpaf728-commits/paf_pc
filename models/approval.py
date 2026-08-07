from fastapi import APIRouter, Form, Request, File, UploadFile
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
import shutil
import os
import uuid
from database import get_db_connection


def get_all_approvals():
    conn = get_db_connection()
    # Ambil kolom yang Anda perlukan saja
    approvals = conn.execute("SELECT id, code_approval, approver_name, sign FROM approvals").fetchall()
    conn.close()
    return [dict(a) for a in approvals]

def add_approval(code_approval, name, sign_path):
    conn = get_db_connection()
    conn.execute("INSERT INTO approvals (code_approval, approver_name, sign) VALUES (?, ?, ?)", 
                 (code_approval, name, sign_path))
    conn.commit()
    conn.close()

def delete_approval(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM approvals WHERE id = ?", (id,))
    conn.commit()
    conn.close()

def get_approval_by_id(id):
    conn = get_db_connection()

    approval = conn.execute(
        """
        SELECT *
        FROM approvals
        WHERE id = ?
        """,
        (id,)
    ).fetchone()

    conn.close()

    return dict(approval) if approval else None

def update_approval(id, code_approval, name, sign_path=None):
    conn = get_db_connection()
    if sign_path:
        # Jika ada tanda tangan baru
        conn.execute("UPDATE approvals SET code_approval = ?, approver_name = ?, sign = ? WHERE id = ?", 
                     (code_approval, name, sign_path, id))
    else:
        # Jika tidak ada tanda tangan baru (tetap pakai yang lama)
        conn.execute("UPDATE approvals SET code_approval = ?, approver_name = ? WHERE id = ?", 
                     (code_approval, name, id))
    conn.commit()
    conn.close()

def get_approvals_by_code(code_approval):
    conn = get_db_connection()
    # Menggunakan LOWER() dan TRIM() untuk memastikan pencarian akurat
    query = "SELECT approver_name FROM approvals WHERE LOWER(TRIM(code_approval)) = LOWER(TRIM(?))"
    approvals = conn.execute(query, (code_approval,)).fetchall()
    conn.close()
    return [dict(a) for a in approvals]

def get_approval_by_name(name):
    conn = get_db_connection()
    approval = conn.execute(
        "SELECT * FROM approvals WHERE approver_name = ?",
        (name,)
    ).fetchone()
    conn.close()

    return dict(approval) if approval else None

def get_approval_signers(code_approval):
    conn = get_db_connection()

    rows = conn.execute("""
        SELECT
            af.box_name,
            a.approver_name,
            a.sign
        FROM approval_flows af
        JOIN approval_flow_detail afd
            ON af.id = afd.flow_id
        JOIN approvals a
            ON afd.approval_id = a.id
        WHERE af.code_approval = ?
        ORDER BY af.box_order, afd.signer_order
    """, (code_approval,)).fetchall()

    conn.close()

    return [dict(row) for row in rows]

def get_all_approvals_with_box():
    conn = get_db_connection()
    rows = conn.execute("""
        SELECT
            a.id,
            a.approver_name,
            a.sign,
            af.box_name
        FROM approvals a
        JOIN approval_flow_detail afd ON a.id = afd.approval_id
        JOIN approval_flows af ON afd.flow_id = af.id
    """).fetchall()
    conn.close()
    return [dict(r) for r in rows]