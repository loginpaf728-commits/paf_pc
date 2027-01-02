from fastapi import APIRouter, Form, Request
from fastapi.responses import FileResponse
from typing import List
from services.generator import WordGenerator
from services.sign_mapping import get_sign_path
from utils import format_with_currency
from services.calculation import calculate_items, calculate_summary
from services.quotation_service import save_quotation
from models.vendor import get_vendor_by_code
from models.department import is_code_exists as is_dept_exists, add_department
from models.sub_department import get_sub_department_by_code, add_sub_department
from services.pdf_converter import convert_docx_to_pdf


import os
import re

router = APIRouter()
generator = WordGenerator()

def _to_float(val, default=0.0):
    try:
        return float(val) if val not in (None, "") else default
    except (TypeError, ValueError):
        return default


@router.post("/generate")
async def generate_paf(
    # --- Data Tabel Item (List) ---
    item_no: List[int] = Form(...),
    item_desc: List[str] = Form(...),
    item_part_no: List[str] = Form(...),
    item_qty: List[int] = Form(...),
    item_unit: List[str] = Form(...),
    item_price: List[float] = Form(...),
    item_total: List[float] = Form(...),

    # --- Data Vendor & Harga (Q1, Q2, Q3) ---
    vendor_q1: str = Form(""),
    vendor_q2: str = Form(""),
    vendor_q3: str = Form(""),
    value_q1: str = Form("0"),
    value_q2: str = Form("0"),
    value_q3: str = Form("0"),

    # --- Informasi Dokumen ---
    paf_number: str = Form(...),
    mr_number: str = Form(...),
    project: str = Form(...),
    purpose: str = Form(...),
    date: str = Form(...),

    department: str = Form(""),
    sub_dept_code: str = Form(""),
    dept_manual_code: str = Form(""),
    dept_manual_name: str = Form(""),
    sub_dept_manual_code: str = Form(""),
    sub_dept_manual_name: str = Form(""),

    vendor_category: str = Form("NORMAL"),
    vat_type: str = Form("NORMAL"),

    # --- Delivery & Terms ---
    order_to: str = Form(""),
    attn_vendor: str = Form(""),
    telp_vendor: str = Form(""),
    address_input: str = Form(...),
    pic_input: str = Form(...),
    phone_input: str = Form(...),
    stock: str = Form(""),
    stock_manual: str = Form(""),
    top: str = Form(""),
    top_manual: str = Form(""),
    others_detail: str = Form(""),
    delivery_term: str = Form(""),
    delivery_date: str = Form(""),
    delivery_term_manual: str = Form(""), 
    delivery_date_manual: str = Form(""),

    # --- Comparison Q2 & Q3 ---
    stock_q2: str = Form(""),
    stock_manual_q2: str = Form(""),
    top_q2: str = Form(""),
    top_manual_q2: str = Form(""),
    delivery_term_q2: str = Form(""),
    delivery_term_manual_q2: str = Form(""),
    delivery_date_q2: str = Form(""),
    delivery_date_manual_q2: str = Form(""),

    stock_q3: str = Form(""),
    stock_manual_q3: str = Form(""),
    top_q3: str = Form(""),
    top_manual_q3: str = Form(""),
    delivery_term_q3: str = Form(""),
    delivery_term_manual_q3: str = Form(""),
    delivery_date_q3: str = Form(""),
    delivery_date_manual_q3: str = Form(""),

    # --- Selection & Reason of Selection ---
    selected_vendor: str = Form(""),
    reason_price: bool = Form(False),
    reason_quality: bool = Form(False),
    reason_leadtime: bool = Form(False),
    reason_principal: bool = Form(False),
    reason_others: bool = Form(False),
    reason_no_comparison: bool = Form(False),
    reason_existing_vendor: bool = Form(False),

    # --- Approval Details ---
    person_1: str = Form(""),
    date_person_1: str = Form(""),
    ttd_person_1: str = Form(None),
    person_2: str = Form("FINANCE"),
    date_person_2: str = Form(""),
    ttd_person_2: str = Form(None),
    person_3: str = Form(""),
    date_person_3: str = Form(""),
    ttd_person_3: str = Form(None),
    person_4: str = Form(...),
    date_person_4: str = Form(""),
    ttd_person_4: str = Form(None),

    # --- Financial ---
    subtotal: float = Form(0.0),
    vat: float = Form(0.0),
    total: float = Form(0.0),
    currency: str = Form(...),
    quotation_no: str = Form(""),
    quotation_vendor: str = Form(""),
    quotation_date: str = Form(""),
):
    # 1. Olah Item menjadi list of dictionaries
    items = []
    for i in range(len(item_no)):
        items.append({
            "no": item_no[i],
            "description": item_desc[i],
            "part_no": item_part_no[i],
            "qty": item_qty[i],
            "unit": item_unit[i],
            "price": item_price[i],
            "total": item_total[i]
        })

    items = calculate_items(items, vendor_category)
    effective_vat_type = "NOL" if vendor_category == "NON_PPN" else vat_type
    summary = calculate_summary(items, effective_vat_type)

    print("===== CALCULATION DEBUG =====")
    print("Vendor Category:", vendor_category)
    print("VAT Type:", vat_type)
    print("Items:", items)
    print("Summary:", summary)
    print("=============================")

    vendor1 = get_vendor_by_code(vendor_q1)
    vendor2 = get_vendor_by_code(vendor_q2)
    vendor3 = get_vendor_by_code(vendor_q3)

    vendor_q1_name = vendor1["name"] if vendor1 else vendor_q1
    vendor_q2_name = vendor2["name"] if vendor2 else vendor_q2
    vendor_q3_name = vendor3["name"] if vendor3 else vendor_q3

    # === SIGNATURE: ambil path langsung dari mapping nama -> file ===
    sign_person_1 = get_sign_path("person_1", person_1) if ttd_person_1 == "yes" else None
    sign_person_2 = get_sign_path("person_2", person_2) if ttd_person_2 == "yes" else None
    sign_person_3 = get_sign_path("person_3", person_3) if ttd_person_3 == "yes" else None
    sign_person_4 = get_sign_path("person_4", person_4) if ttd_person_4 == "yes" else None

    print("DEBUG SIGN:", sign_person_1, sign_person_2, sign_person_3, sign_person_4)
    print("DEBUG VENDOR NAMES:")
    print(f"Q1: '{vendor_q1}', Q2: '{vendor_q2}', Q3: '{vendor_q3}'")

    subtotal = summary["subtotal"]
    vat = summary["vat"]
    total = summary["total"]

    # FORMAT UNTUK WORD
    for item in items:
        item["currency"] = currency
        # item["price"] = format_with_currency(item["price"], currency)
        # item["total"] = format_with_currency(item["total"], currency)

    # 2. Split Nama & Alamat
    vendor_parts = order_to.split(" - ")

    # Resolve dropdown "manual" -> pakai isian manual
    resolved_stock = stock_manual if stock == "manual" else stock
    resolved_top = top_manual if top_manual else top

# Tidak perlu lagi memanggil request.form.get
    resolved_delivery_term = delivery_term_manual if delivery_term == "manual" else delivery_term
    resolved_delivery_date = delivery_date_manual if delivery_date == "manual" else delivery_date

    resolved_stock_q2 = stock_manual_q2 if stock_q2 == "manual" else stock_q2
    resolved_top_q2 = top_manual_q2 if top_q2 == "manual" else top_q2
    resolved_delivery_term_q2 = delivery_term_manual_q2 if delivery_term_q2 == "manual" else delivery_term_q2
    resolved_delivery_date_q2 = delivery_date_manual_q2 if delivery_date_q2 == "manual" else delivery_date_q2

    resolved_stock_q3 = stock_manual_q3 if stock_q3 == "manual" else stock_q3
    resolved_top_q3 = top_manual_q3 if top_q3 == "manual" else top_q3
    resolved_delivery_term_q3 = delivery_term_manual_q3 if delivery_term_q3 == "manual" else delivery_term_q3
    resolved_delivery_date_q3 = delivery_date_manual_q3 if delivery_date_q3 == "manual" else delivery_date_q3

    print("TOP DITERIMA:", top)
    print("TOP MANUAL DITERIMA:", top_manual)
    print("TOP FINAL:", resolved_top)

    # 3. Struktur Final untuk Word
    # NOTE: key-key di sini HARUS persis sama dengan nama placeholder {{ }}
    # di dalam template PAF_3.docx, kalau tidak docxtpl akan render kosong.
    resolved_dept_code = department
    if department == "manual" and dept_manual_name.strip():
        resolved_dept_code = (dept_manual_code.strip() or dept_manual_name.strip()[:6]).upper()
        if not is_dept_exists(resolved_dept_code):
            add_department(resolved_dept_code, dept_manual_name.strip())

    resolved_sub_dept_code = sub_dept_code
    if sub_dept_code == "manual" and sub_dept_manual_name.strip():
        resolved_sub_dept_code = (sub_dept_manual_code.strip() or sub_dept_manual_name.strip()[:6]).upper()
        if resolved_dept_code and resolved_dept_code != "manual" and not get_sub_department_by_code(resolved_sub_dept_code):
            addr_lines = [line.strip() for line in address_input.splitlines() if line.strip()]
            company_name = addr_lines[0] if len(addr_lines) > 1 else ""
            company_address = "\n".join(addr_lines[1:]) if len(addr_lines) > 1 else address_input.strip()
            add_sub_department(
                resolved_dept_code,
                resolved_sub_dept_code,
                sub_dept_manual_name.strip(),
                pic_input.strip(),
                phone_input.strip(),
                company_name,
                company_address
            )

    val_q1 = _to_float(value_q1)
    val_q2 = _to_float(value_q2)
    val_q3 = _to_float(value_q3)

    final_data = {
        "paf_number": paf_number,
        "mr_number": mr_number,
        "project": project,
        "purpose": purpose,
        "date": date,
        "vendor_name": vendor_parts[0],
        "vendor_address": vendor_parts[1] if len(vendor_parts) > 1 else "",
        "deliver_to_address": address_input,
        "attn_vendor": attn_vendor,
        "telp_vendor": telp_vendor,
        "attn_internal": pic_input,
        "telp_internal": phone_input,
        "stock": resolved_stock,
        "top": resolved_top,
        "delivery_term": resolved_delivery_term,  # Gunakan variabel resolved
        "delivery_date": resolved_delivery_date,
        "stock_q2": resolved_stock_q2,
        "top_q2": resolved_top_q2,
        "delivery_term_q2": resolved_delivery_term_q2,
        "delivery_date_q2": resolved_delivery_date_q2,
        "stock_q3": resolved_stock_q3,
        "top_q3": resolved_top_q3,
        "delivery_term_q3": resolved_delivery_term_q3,
        "delivery_date_q3": resolved_delivery_date_q3,
        "items": items,

        "currency": currency,
        "subtotal": subtotal,
        "vat": vat,
        "total": total,

        "others_detail": others_detail,

        "selected_vendor": selected_vendor,
        "reason_price": reason_price,
        "reason_quality": reason_quality,
        "reason_leadtime": reason_leadtime,
        "reason_principal": reason_principal,
        "reason_others": reason_others,
        "reason_no_comparison": reason_no_comparison,
        "reason_existing_vendor": reason_existing_vendor,

        "departments": resolved_dept_code,
        "sub_departments": resolved_sub_dept_code,

        "vendor_q1": vendor_q1_name,
        "vendor_q2": vendor_q2_name,
        "vendor_q3": vendor_q3_name,
        "value_q1": format_with_currency(val_q1, currency) if val_q1 else "",
        "value_q2": format_with_currency(val_q2, currency) if val_q2 else "",
        "value_q3": format_with_currency(val_q3, currency) if val_q3 else "",

        # Approval — nama & tanggal ditampilkan sebagai teks di docx
        "person_1": person_1,
        "date_person_1": date_person_1,
        "person_2": person_2,
        "date_person_2": date_person_2,
        "person_3": person_3,
        "date_person_3": date_person_3,
        "person_4": person_4,
        "date_person_4": date_person_4,

        # Signature — WordGenerator yang proses jadi InlineImage
        "show_sign_1": ttd_person_1 == "yes",
        "show_sign_2": ttd_person_2 == "yes",
        "show_sign_3": ttd_person_3 == "yes",
        "show_sign_4": ttd_person_4 == "yes",
        "sign_person_1": sign_person_1,
        "sign_person_2": sign_person_2,
        "sign_person_3": sign_person_3,
        "sign_person_4": sign_person_4,

        # "subtotal": format_with_currency(subtotal, currency),
        # "vat": format_with_currency(vat, currency),
        # "total": format_with_currency(total, currency),
    }

    # 4. Generate & Save
    output_dir = "/tmp/output" if os.environ.get("VERCEL") else "output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "hasil.docx")

    quotation_data = {
        "vendor": vendor_parts[0],
        "quotation_no": quotation_no,
        "date": date,
        "subtotal": subtotal,
        "vat": vat,
        "total": total,
        "items": items
    }

    quotation_id = save_quotation(quotation_data)
    print("Quotation saved:", quotation_id)

    generator.generate(final_data)

    # Nama vendor untuk nama file
    vendor_filename = vendor_parts[0] if vendor_parts else ""

    # Hilangkan awalan PT, CV, UD, PD
    vendor_filename = re.sub(
        r'^(PT\.?|CV\.?|UD\.?|PD\.?)\s+',
        '',
        vendor_filename,
        flags=re.IGNORECASE
    ).strip()

    # Opsional: ganti karakter yang tidak aman untuk nama file
    vendor_filename = re.sub(r'[\\/:*?"<>|]', '', vendor_filename)

    base_filename = f"{paf_number.replace('/', '-')}-{vendor_filename}".strip("-")
    if not base_filename:
        base_filename = "PAF"

    with open(os.path.join(output_dir, ".last_filename.txt"), "w", encoding="utf-8") as f:
        f.write(base_filename)

    return FileResponse(
        path=output_path,
        filename=f"{base_filename}.docx",
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )

@router.post("/export-pdf")
async def export_pdf():
    from fastapi.responses import JSONResponse

    output_dir = "/tmp/output" if os.environ.get("VERCEL") else "output"
    docx_path = os.path.join(output_dir, "hasil.docx")

    if not os.path.exists(docx_path):
        return JSONResponse(
            status_code=400,
            content={"error": "File Word belum dibuat"}
        )

    try:
        pdf_path = convert_docx_to_pdf(docx_path)
    except FileNotFoundError:
        return JSONResponse(
            status_code=501,
            content={"error": "Export PDF membutuhkan LibreOffice (tidak tersedia di Vercel Serverless). Gunakan Generate Word (.docx) atau deploy lewat Docker di Railway/Render."}
        )

    base_filename = "PAF"
    meta_path = os.path.join(output_dir, ".last_filename.txt")
    if os.path.exists(meta_path):
        with open(meta_path, "r", encoding="utf-8") as f:
            saved_name = f.read().strip()
            if saved_name:
                base_filename = saved_name

    return FileResponse(
        path=pdf_path,
        filename=f"{base_filename}.pdf",
        media_type="application/pdf"
    )