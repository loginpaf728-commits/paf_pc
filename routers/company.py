from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from models.company import get_all_companies, add_company, delete_company, update_company

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/master/companies")
async def read_companies(request: Request):
    data = get_all_companies()
    return templates.TemplateResponse(request=request, name="master_company.html", context={"request": request, "data": data})

@router.post("/master/companies/create")
async def create_company(code: str = Form(...), name: str = Form(...), address: str = Form(...)):
    add_company(code, name, address)
    return RedirectResponse(url="/master/companies", status_code=303)

@router.get("/master/companies/delete/{code}")
async def remove_company(code: str):
    delete_company(code)
    return RedirectResponse(
        url="/master/companies",
        status_code=303
    )
@router.get("/api/companies")
async def get_companies_api():
    return get_all_companies()

# Update import di atas
from models.company import get_all_companies, add_company, delete_company, get_company_by_code, update_company

# Tambahkan rute ini
@router.get("/master/companies/edit/{code}")
async def edit_company_page(request: Request, code: str):
    company = get_company_by_code(code)
    return templates.TemplateResponse(request=request, name="edit_company.html", context={"request": request, "c": company})

@router.post("/master/companies/update/{code}")
async def update_company_data(code: str, name: str = Form(...), address: str = Form(...)):
    update_company(code, name, address)
    return RedirectResponse(url="/master/companies", status_code=303)