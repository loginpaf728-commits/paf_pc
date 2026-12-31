from fastapi import APIRouter, Form, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import os

load_dotenv()

router = APIRouter()
templates = Jinja2Templates(directory="templates")

PASSWORD = os.getenv("APP_PASSWORD")

@router.get("/login-page")
async def login_page(request: Request):
 return templates.TemplateResponse(
    name="login.html",
    request=request
)

@router.post("/login")
async def login(password: str = Form(...)):
    if password == PASSWORD:
        return {"success": True}

    return JSONResponse(
        status_code=401,
        content={"success": False}
    )
