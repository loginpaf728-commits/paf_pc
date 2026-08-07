from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
# Pastikan import-nya mencakup is_code_exists
# Pastikan import-nya mencakup is_code_exists
from models.department import (
    get_all_departments, 
    add_department, 
    get_department_by_code, 
    delete_department_by_code, 
    update_department_by_code,
    is_code_exists  # <--- Tambahkan ini
)

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# --- RUTE HALAMAN WEB (Untuk Browser) ---
@router.get("/master/departments")
async def read_depts(request: Request):
    depts = get_all_departments()
    return templates.TemplateResponse(
        request=request, 
        name="master_department.html", 
        context={"request": request, "depts": depts}
    )

# --- RUTE API (Untuk JavaScript fetch) ---
@router.get("/api/departments") # Gunakan 's' agar konsisten
async def api_get_departments():
    return get_all_departments() # FastAPI otomatis mengubah list dict menjadi JSON

# --- RUTE POST ---
@router.post("/master/departments/create")
async def create_dept(request: Request, code: str = Form(...), name: str = Form(...)):
    # 1. Validasi jika kode sudah ada
    if is_code_exists(code):
        return templates.TemplateResponse(request, "master_department.html", {
            "request": request, 
            "depts": get_all_departments(), 
            "error": "Kode tersebut sudah ada!" # Pesan error ini yang akan muncul
        })
    
    # 2. Jika tidak ada, simpan data
    add_department(code, name)
    
    # 3. Redirect ke halaman daftar agar bersih
    return RedirectResponse(url="/master/departments", status_code=303)

# Tambahkan fungsi delete_department dan update_department di bawah create_dept
# @router.post("/master/departments/delete/{code}")
# async def delete_dept(code: str):
#     # Panggil fungsi dari model Anda untuk menghapus berdasarkan code
#     # Contoh: delete_department_by_code(code)
#     return RedirectResponse(url="/master/departments", status_code=303)

@router.post("/master/departments/delete/{code}")
async def delete_dept(code: str):
    print("DELETE:", code)
    delete_department_by_code(code)
    return RedirectResponse(url="/master/departments", status_code=303)

@router.post("/master/departments/update/{code}")
async def update_dept(code: str, name: str = Form(...)):
    # PANGGIL FUNGSI UPDATE DI SINI
    update_department_by_code(code, name) 
    return RedirectResponse(url="/master/departments", status_code=303)

@router.get("/master/departments/edit/{code}")
async def edit_dept_page(request: Request, code: str):
    dept = get_department_by_code(code) # Ambil data dari model
    if not dept:
        return RedirectResponse(url="/master/departments")
        
    return templates.TemplateResponse(
        request=request, 
        name="edit_department.html", 
        context={"request": request, "dept": dept}
    )
@router.post("/master/departments/update/{old_code}")
async def update_dept(old_code: str, code: str = Form(...), name: str = Form(...)):
    update_department_by_code(old_code, code, name)
    return RedirectResponse(url="/master/departments", status_code=303)