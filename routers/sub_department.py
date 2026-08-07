from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from models.sub_department import (
    get_all_sub_departments,
    add_sub_department,
    delete_sub_department,
    get_sub_department_by_code,
    update_sub_department,
    get_sub_department_by_id
)

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/api/subdepartments")
async def api_get_sub_depts():
    return get_all_sub_departments()


@router.get("/master/sub-departments")
async def read_sub_depts(request: Request):
    sub_depts = get_all_sub_departments()
    return templates.TemplateResponse(
        request=request,
        name="master_sub_department.html",
        context={
            "request": request,
            "sub_depts": sub_depts
        }
    )


@router.post("/master/sub-departments/create")
async def create_sub_dept(
    dept_code: str = Form(...),
    code: str = Form(...),
    name: str = Form(...),
    pic: str = Form(...),
    phone: str = Form(...),
    company_name: str = Form(...),
    company_address: str = Form(...),
):
    add_sub_department(
        dept_code,
        code,
        name,
        pic,
        phone,
        company_name,
        company_address
    )

    return RedirectResponse(
        url="/master/sub-departments",
        status_code=303
    )


@router.get("/master/sub-departments/delete/{id}")
async def delete_sub_dept(id: int):
    delete_sub_department(id)
    return RedirectResponse(
        url="/master/sub-departments",
        status_code=303
    )


@router.get("/api/subdepartment/{code}")
async def api_get_sub_dept(code: str):
    return get_sub_department_by_code(code)


@router.get("/master/sub-departments/edit/{id}")
async def edit_sub_dept_page(request: Request, id: int):
    sub_dept = get_sub_department_by_id(id)

    return templates.TemplateResponse(
        request=request,
        name="edit_sub_department.html",
        context={
            "request": request,
            "s": sub_dept
        }
    )


@router.post("/master/sub-departments/update/{id}")
async def update_sub_dept(
    id: int,
    dept_code: str = Form(...),
    code: str = Form(...),
    name: str = Form(...),
    pic: str = Form(...),
    phone: str = Form(...),
    company_name: str = Form(...),
    company_address: str = Form(...),
):
    update_sub_department(
        id,
        dept_code,
        code,
        name,
        pic,
        phone,
        company_name,
        company_address
    )

    return RedirectResponse(
        url="/master/sub-departments",
        status_code=303
    )