import os
import uuid
import shutil
from fastapi import APIRouter, Form, Request, File, UploadFile, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, FileResponse
from database import get_db_connection
from models.approval import (
    get_all_approvals,
    add_approval,
    delete_approval,
    get_approval_by_id,
    update_approval,
    get_approvals_by_code,
    get_all_approvals_with_box,
)

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Folder penyimpanan: di Vercel hanya /tmp yang bisa ditulis
WRITABLE_SIGN_DIR = "/tmp/sign" if os.environ.get("VERCEL") else "output/sign"
REPO_SIGN_DIR = "output/sign"
os.makedirs(WRITABLE_SIGN_DIR, exist_ok=True)


@router.get("/output/sign/{filename}")
async def serve_sign_image(filename: str):
    safe_name = os.path.basename(filename)
    for folder in (WRITABLE_SIGN_DIR, REPO_SIGN_DIR):
        path = os.path.join(folder, safe_name)
        if os.path.exists(path):
            return FileResponse(path)
    raise HTTPException(status_code=404, detail="Signature image not found")


@router.get("/api/approvals")
async def api_get_approvals():
    return get_all_approvals()


@router.get("/master/approvals")
async def read_approvals(request: Request):
    data = get_all_approvals()
    return templates.TemplateResponse(
        request=request,
        name="master_approval.html",
        context={"approvals": data}
    )


@router.post("/master/approvals/create")
async def create_approval(
    code_approval: str = Form(...),
    name: str = Form(...),
    file: UploadFile = File(...)
):
    extension = os.path.splitext(file.filename)[1]
    save_name = f"{uuid.uuid4()}{extension}"
    file_path = os.path.join(WRITABLE_SIGN_DIR, save_name)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    add_approval(code_approval, name, save_name)

    return RedirectResponse(url="/master/approvals", status_code=303)


@router.get("/master/approvals/delete/{id}")
async def delete_approval_route(id: int):
    approval = get_approval_by_id(id)
    if approval and approval['sign']:
        safe_name = os.path.basename(approval['sign'])
        file_path = os.path.join(WRITABLE_SIGN_DIR, safe_name)
        if os.path.exists(file_path):
            os.remove(file_path)

    delete_approval(id)
    return RedirectResponse(url="/master/approvals", status_code=303)


@router.get("/master/approvals/edit/{id}")
async def edit_approval_page(request: Request, id: int):
    approval = get_approval_by_id(id)
    return templates.TemplateResponse(
        request=request,
        name="edit_approval.html",
        context={"a": approval}
    )


@router.post("/master/approvals/update/{id}")
async def update_approval_route(
    id: int,
    code_approval: str = Form(...),
    name: str = Form(...),
    file: UploadFile = File(None)
):
    sign_filename = None
    if file and file.filename:
        extension = os.path.splitext(file.filename)[1]
        save_name = f"{uuid.uuid4()}{extension}"
        file_path = os.path.join(WRITABLE_SIGN_DIR, save_name)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        sign_filename = save_name

    update_approval(id, code_approval, name, sign_filename)
    return RedirectResponse(url="/master/approvals", status_code=303)


@router.get("/form")
async def show_form(request: Request):
    context = {
        "request": request,
        "approvals": get_all_approvals_with_box(),
    }
    return templates.TemplateResponse(
        request=request,
        name="form.html",
        context=context
    )


def get_approval_signers(code_approval):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            af.box_name,
            a.approver_name,
            a.sign
        FROM approval_flows af
        JOIN approval_flow_detail afd
            ON af.id = afd.flow_id
        JOIN approvals a
            ON afd.approval_id = a.id
        WHERE af.code_approval = %s
        ORDER BY af.box_order, afd.signer_order
    """, (code_approval,))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [dict(r) for r in rows]
