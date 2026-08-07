import os
import psycopg2
from dotenv import load_dotenv

# Memuat variabel lingkungan dari file .env
load_dotenv()

def get_db_connection():
    DATABASE_URL = os.getenv("DATABASE_URL")

    if not DATABASE_URL:
        raise Exception("DATABASE_URL belum ada di environment variable atau file .env")

    # Membuat dan mengembalikan koneksi ke PostgreSQL Supabase
    conn = psycopg2.connect(DATABASE_URL)
    return conn