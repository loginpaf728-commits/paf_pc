import os
import psycopg2
from dotenv import load_dotenv

# Memuat variabel dari .env
load_dotenv()

def test_connection():
    db_url = os.getenv("DATABASE_URL")
    
    if not db_url:
        print("❌ Error: DATABASE_URL tidak ditemukan di file .env")
        return

    try:
        conn = psycopg2.connect(db_url)
        print("✅ Berhasil terkoneksi ke database!")
        conn.close()
    except Exception as e:
        print(f"❌ Gagal terkoneksi: {e}")

if __name__ == "__main__":
    test_connection()