
import os
from routers.login import router as login_router
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

# 1. IMPORT ROUTER (Pastikan path-nya sesuai)
from routers.vendor import router as vendor_router
from routers.master import router as master_router
from routers.upload import router as upload_router
from routers.generate import router as generate_router
from routers.department import router as dept_router
from routers.sub_department import router as sub_dept_router
from routers.company import router as company_router
from routers.approval import router as approval_router

# 2. IMPORT SERVICES & DB
from database import init_db
from services.quotation_parser import QuotationParser
from services.generator import WordGenerator

from fastapi.staticfiles import StaticFiles


# 3. INSIALISASI APLIKASI
app = FastAPI()
app.include_router(login_router)
# Pastikan folder ada
if not os.path.exists("output/sign"):
    os.makedirs("output/sign")

# 4. KONFIGURASI
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.mount("/output/sign", StaticFiles(directory="output/sign"), name="signs")

# Inisialisasi Database & Services
init_db()
parser = QuotationParser()
generator = WordGenerator()

# 5. REGISTRASI ROUTER
import routers.vendor
print(f"DEBUG: Lokasi file vendor yang dibaca: {routers.vendor.__file__}")
# TAMBAHKAN BARIS INI SEBELUM app.include_router
print(f"DEBUG: Tipe vendor_router: {type(vendor_router)}")
print(f"DEBUG: Apakah vendor_router punya routes? {len(vendor_router.routes)}")
app.include_router(vendor_router)
app.include_router(master_router)
app.include_router(upload_router)
app.include_router(generate_router)
app.include_router(dept_router)
app.include_router(sub_dept_router)
app.include_router(company_router)
app.include_router(approval_router)


# 6. PRINT DEBUGGING (Untuk memastikan rute terdaftar)
print("--- RUTE YANG TERDAFTAR ---")
for route in app.routes:
    if hasattr(route, "path"):
        print(f"Path: {route.path}")
print("---------------------------")

# 7. RUTE UTAMA
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="web/index.html", context={"request": request})