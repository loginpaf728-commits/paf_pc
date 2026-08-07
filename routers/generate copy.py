from fastapi import APIRouter, Form, Request
from fastapi.responses import FileResponse
from typing import List
from services.generator import WordGenerator
from services.sign_mapping import get_sign_path 
from utils import format_with_currency
from services.calculation import calculate_items, calculate_summary
from services.quotation_service import save_quotation
from models.vendor import get_vendor_by_code
from models.approval import get_approval_by_name
# from models.approval import (
#     get_approval_by_name,
#     get_approval_signers
# )
import os

router = APIRouter()
generator = WordGenerator()

@router.post("/generate")
async def generate_paf(
    # --- Data Tabel Item (List) ---
    item_no: List[int] = Form(...),
    item_desc: List[str] = Form(...),
    item_part_no: List[str] = Form(...),
    item_qty: List[float] = Form(...),
    item_unit: List[str] = Form(...),
    item_price: List[float] = Form(...),
    item_total: List[float] = Form(...),

    # --- Data Vendor & Harga (Q1, Q2, Q3) ---
    vendor_q1: str = Form(""),
    vendor_q2: str = Form(""),
    vendor_q3: str = Form(""),
    value_q1: float = Form(0.0),          # Harga Q1
    value_q2: float = Form(0.0),          # Harga Q2
    value_q3: float = Form(0.0),          # Harga Q3

    # --- Informasi Dokumen ---
    paf_number: str = Form(...),
    mr_number: str = Form(...),
    project: str = Form(...),
    purpose: str = Form(...),
    date: str = Form(...),

    department: str = Form(""),
    sub_dept_code: str = Form(""),

    vendor_category: str = Form("NORMAL"),
    vat_type: str = Form("NORMAL"),

    # --- Delivery & Terms ---
    order_to: str = Form(""),
    attn_vendor: str = Form(""),
    telp_vendor: str = Form(""),
    address_input: str = Form(...),
    pic_input: str = Form(...),    # Harus sama dengan name="pic_input"
    phone_input: str = Form(...),
    stock: str = Form(""),
    stock_manual: str = Form(""),
    top: str = Form(""),
    top_manual: str = Form(""),
    others_detail: str = Form(""),
    delivery_term: str = Form(""),
    delivery_date: str = Form(""),
    

    # --- Selection & Reason of Selection ---
    selected_vendor: str = Form(""),       # "q1" / "q2" / "q3"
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
    ttd_person_1: str = Form(None),  # default "no" jika tidak dicentang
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
    # print("========== DEBUG ==========")
    # print("top:", top)
    # print("top_manual:", top_manual)
    # print("===========================")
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
    # HITUNG OTOMATIS DI SINI
    items = calculate_items(
        items,
        vendor_category
    )

    summary = calculate_summary(
        items,
        vat_type
    )
    print("===== CALCULATION DEBUG =====")
    print("Vendor Category:", vendor_category)
    print("VAT Type:", vat_type)
    print("Items:", items)
    print("Summary:", summary)
    print("=============================")

    data = {
        "person_1": person_1,
        "ttd_person_1": ttd_person_1,
        "person_2": person_2,
        "ttd_person_2": ttd_person_2,
        "person_3": person_3,
        "ttd_person_3": ttd_person_3,
        "person_4": person_4,
        "ttd_person_4": ttd_person_4,
        # ... data lainnya
    }
    
    vendor1 = get_vendor_by_code(vendor_q1)
    vendor2 = get_vendor_by_code(vendor_q2)
    vendor3 = get_vendor_by_code(vendor_q3)

    vendor_q1_name = vendor1["name"] if vendor1 else vendor_q1
    vendor_q2_name = vendor2["name"] if vendor2 else vendor_q2
    vendor_q3_name = vendor3["name"] if vendor3 else vendor_q3

    print("DEBUG SIGN:", final_data.get("sign_person_1"), final_data.get("show_sign_1"))

    # === SIGNATURE: ambil path langsung dari mapping, bukan dari DB ===
    sign_person_1 = get_sign_path("person_1", person_1) if ttd_person_1 == "yes" else None
    sign_person_2 = get_sign_path("person_2", person_2) if ttd_person_2 == "yes" else None
    sign_person_3 = get_sign_path("person_3", person_3) if ttd_person_3 == "yes" else None
    sign_person_4 = get_sign_path("person_4", person_4) if ttd_person_4 == "yes" else None


    print("DEBUG VENDOR NAMES (Converted):")
    print("DEBUG VENDOR NAMES:")
    print(f"Q1: '{vendor_q1}', Q2: '{vendor_q2}', Q3: '{vendor_q3}'")

    subtotal = summary["subtotal"]
    vat = summary["vat"]
    total = summary["total"]

    # FORMAT UNTUK WORD
    for item in items:
        item["price"] = format_with_currency(
            item["price"],
            currency
        )

        item["total"] = format_with_currency(
            item["total"],
            currency
        )

    # 2. Split Nama & Alamat
    vendor_parts = order_to.split(" - ")

    # Resolve dropdown "manual" -> pakai isian manual
    resolved_stock = stock_manual if stock == "manual" else stock
    resolved_top = top_manual if top == "manual" else top

    # 3. Struktur Final untuk Word
    # NOTE: key-key di sini HARUS persis sama dengan nama placeholder {{ }}
    # di dalam template PAF_3.docx, kalau tidak docxtpl akan render kosong.
    print("TOP DITERIMA:", top)
    print("TOP MANUAL DITERIMA:", top_manual)

    resolved_top = top_manual if top_manual else top

    print("TOP FINAL:", resolved_top)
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
        "attn_internal": pic_input,     # Key ini (attn_internal) yang akan dipanggil di Word
        "telp_internal": phone_input,    
        "stock": resolved_stock,
        "top": resolved_top,
        "delivery_term": delivery_term,
        "delivery_date": delivery_date,
        "items": items,

        "others_detail": others_detail,

        "selected_vendor": selected_vendor,
        "reason_price": reason_price,
        "reason_quality": reason_quality,
        "reason_leadtime": reason_leadtime,
        "reason_principal": reason_principal,
        "reason_others": reason_others,
        "reason_no_comparison": reason_no_comparison,
        "reason_existing_vendor": reason_existing_vendor,

        # sesuai placeholder di docx: {{ departments }} & {{ sub_departments }}
        "departments": department,
        "sub_departments": sub_dept_code,

        # template pakai 3 variabel flat, bukan nested dict
        "vendor_q1": vendor_q1_name,
        "vendor_q2": vendor_q2_name,
        "vendor_q3": vendor_q3_name,
        "value_q1": format_with_currency(value_q1, currency),
        # "value_q1": value_q1,
        # "value_q2": value_q2,
        "value_q2": format_with_currency(value_q2, currency),
        # "value_q3": value_q3,
        "value_q3": format_with_currency(value_q3, currency),

 # Approval — nama & tanggal ditampilkan sebagai teks di docx
        "person_1": person_1,
        "date_person_1": date_person_1,
        "person_2": person_2,
        "date_person_2": date_person_2,
        "person_3": person_3,
        "date_person_3": date_person_3,
        "person_4": person_4,
        "date_person_4": date_person_4,
        "show_sign_1": ttd_person_1 == "yes",
        "show_sign_2": ttd_person_2 == "yes",
        "show_sign_3": ttd_person_3 == "yes",
        "show_sign_4": ttd_person_4 == "yes",
        "sign_person_1": sign_person_1,
        "sign_person_2": sign_person_2,
        "sign_person_3": sign_person_3,
        "sign_person_4": sign_person_4,

        "subtotal": format_with_currency(subtotal, currency),
        "vat": format_with_currency(vat, currency),
        "total": format_with_currency(total, currency),

        # "subtotal": subtotal,
        # "vat": vat,
        # "total": total
        
    }

    # 4. Generate & Save
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "hasil.docx")

    quotation_data = {
        "vendor": vendor_parts[0],
        "quotation_no": "",
        "date": date,
        "subtotal": subtotal,
        "vat": vat,
        "total": total,
        "items": items
    }


    quotation_id = save_quotation(
        quotation_data
    )

    print("Quotation saved:", quotation_id)
    generator.generate(final_data)

    return FileResponse(
        path=output_path,
        filename=f"PAF_{paf_number.replace('/', '-')}.docx"
    )