from fastapi import APIRouter, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
import shutil
import os

from services.quotation_parser import QuotationParser


router = APIRouter()
templates = Jinja2Templates(directory="templates")
parser = QuotationParser()


@router.get("/form-paf")
def manual_paf_form(request: Request):
    data = {
        "vendor": "",
        "quotation_no": "",
        "date": "",
        "subtotal": 0,
        "vat": 0,
        "total": 0,
        "items": [
            {
                "no": 1,
                "description": "",
                "part_no": "",
                "qty": "",
                "unit": "",
                "price": "",
                "total": 0
            }
        ]
    }
    return templates.TemplateResponse(
        request=request,
        name="paf_form.html",
        context={
            "request": request,
            "data": data,
            "pdf_path": "",
            "warning": None
        }
    )


@router.post("/upload")
def upload_file(request: Request, file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        return templates.TemplateResponse(
            request=request,
            name="web/upload.html",
            context={
                "request": request,
                "error": "File harus PDF"
            }
        )

    upload_dir = "/tmp/uploads" if os.environ.get("VERCEL") else "uploads"
    os.makedirs(upload_dir, exist_ok=True)

    pdf_path = os.path.join(upload_dir, os.path.basename(file.filename))

    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)


    # Gemini / Regex parsing
    data = parser.parse(pdf_path)
    warning = None

    if not data:
        data = {
            "vendor": "",
            "quotation_no": "",
            "date": "",
            "subtotal": 0,
            "vat": 0,
            "total": 0,
            "items": []
        }
        warning = "Teks PDF tidak terbaca otomatis (kemungkinan PDF hasil scan/gambar). Silakan isi detail pembelian secara manual."

    return templates.TemplateResponse(
        request=request,
        name="paf_form.html",
        context={
            "request": request,
            "data": data,
            "pdf_path": pdf_path,
            "warning": warning
        }
    )