from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
# Mengimpor semua fungsi model dalam satu baris agar rapi
from models.vendor import get_all_vendors, get_vendor_by_code, add_vendor, delete_vendor, update_vendor

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# --- Rute untuk menampilkan halaman Master Vendor ---
@router.get("/master/vendor")
async def read_vendors(request: Request):
    vendors = get_all_vendors()
    return templates.TemplateResponse(
        request=request, 
        name="master_vendor.html", 
        context={"request": request, "vendors": vendors}
    )

# --- API untuk Frontend (Autofill) ---
@router.get("/api/vendors")
async def api_get_vendors():
    return get_all_vendors()

@router.get("/api/vendor/{code}")
async def api_get_vendor(code: str):
    return get_vendor_by_code(code)

# --- Route untuk Create ---
@router.post("/master/vendor/create")
async def create_vendor(
    request: Request,
    code: str = Form(...),
    name: str = Form(...),
    address: str = Form(""),
    pic: str = Form(""),
    phone: str = Form("")
):
    if get_vendor_by_code(code):
        return templates.TemplateResponse(
            request=request,
            name="master_vendor.html",
            context={
                "request": request,
                "vendors": get_all_vendors(),
                "error": f"Kode vendor '{code}' sudah terdaftar!"
            }
        )
    add_vendor(code, name, address, pic, phone)
    return RedirectResponse(url="/master/vendor", status_code=303)

@router.get("/master/vendor/delete/{code}")
async def delete_vendor_route(code: str):
    delete_vendor(code)
    return RedirectResponse(url="/master/vendor", status_code=303)

from models.vendor import update_vendor # Jangan lupa import

@router.get("/master/vendor/edit/{code}")
async def edit_vendor_page(request: Request, code: str):
    vendor = get_vendor_by_code(code)
    return templates.TemplateResponse(
        request=request, 
        name="edit_vendor.html", 
        context={"request": request, "v": vendor}
    )

@router.post("/master/vendor/update/{code}")
async def update_vendor_route(
    code: str,
    name: str = Form(...),
    address: str = Form(""),
    pic: str = Form(""),
    phone: str = Form("")
):
    update_vendor(code, name, address, pic, phone)
    return RedirectResponse(url="/master/vendor", status_code=303)

