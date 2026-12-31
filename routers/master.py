from fastapi import APIRouter
from database import get_db_connection

router = APIRouter()


@router.get("/api/departments")
async def get_departments():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM departments")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(d) for d in data]


@router.get("/api/subdepartments")
async def get_subdepartments():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sub_departments")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(d) for d in data]
