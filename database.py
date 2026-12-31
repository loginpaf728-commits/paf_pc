import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL belum diset di file .env")
    return psycopg2.connect(database_url, cursor_factory=RealDictCursor)


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendors (
            code TEXT PRIMARY KEY,
            name TEXT,
            address TEXT,
            pic TEXT,
            phone TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            code TEXT PRIMARY KEY,
            name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sub_departments (
            id SERIAL PRIMARY KEY,
            department_code TEXT REFERENCES departments(code),
            code TEXT,
            name TEXT,
            pic TEXT,
            phone TEXT,
            company_name TEXT,
            company_address TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS company_addresses (
            code TEXT PRIMARY KEY,
            name TEXT,
            address TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS approvals (
            id SERIAL PRIMARY KEY,
            approver_name TEXT,
            code_approval TEXT,
            sign TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS approval_flows (
            id SERIAL PRIMARY KEY,
            code_approval TEXT,
            box_order INTEGER,
            box_name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS approval_flow_detail (
            id SERIAL PRIMARY KEY,
            flow_id INTEGER REFERENCES approval_flows(id),
            approval_id INTEGER REFERENCES approvals(id),
            signer_order INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotations (
            id SERIAL PRIMARY KEY,
            vendor TEXT,
            quotation_no TEXT UNIQUE,
            quotation_date TEXT,
            subtotal DOUBLE PRECISION,
            vat DOUBLE PRECISION,
            total DOUBLE PRECISION,
            pdf_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotation_items (
            id SERIAL PRIMARY KEY,
            quotation_id INTEGER REFERENCES quotations(id),
            code TEXT,
            part_no TEXT,
            description TEXT,
            quantity DOUBLE PRECISION,
            unit TEXT,
            unit_price DOUBLE PRECISION,
            discount DOUBLE PRECISION,
            total DOUBLE PRECISION
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Database Supabase (PostgreSQL) & Tabel siap digunakan!")
