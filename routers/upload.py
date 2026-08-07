from fastapi import APIRouter, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
import shutil
import os

from services.quotation_parser import QuotationParser


router = APIRouter()
templates = Jinja2Templates(directory="templates")
parser = QuotationParser()


@router.post("/upload")
async def upload_file(request: Request, file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        return templates.TemplateResponse(
            request=request,
            name="web/upload.html",
            context={
                "request": request,
                "error": "File harus PDF"
            }
        )

    os.makedirs("uploads", exist_ok=True)

    pdf_path = os.path.join("uploads", file.filename)

    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)


    # Gemini / Regex parsing
    data = parser.parse(pdf_path)
    


    return templates.TemplateResponse(
        request=request,
        name="paf_form.html",
        context={
            "request": request,
            "data": data,
            "pdf_path": pdf_path
        }
    )