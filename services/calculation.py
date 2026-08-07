from decimal import Decimal, ROUND_HALF_UP

def round_half_up(value, decimals=2):
    q = Decimal(10) ** -decimals
    return float(Decimal(str(value)).quantize(q, rounding=ROUND_HALF_UP))

def calculate_items(items, vendor_category):
    for item in items:
        price_str = str(item.get("price", 0)).replace(',', '')
        price = float(price_str)
        qty = float(item.get("qty", 0))

        if vendor_category == "PERORANGAN_JASA":
            price = price / 0.975

        item["price"] = round_half_up(price, 2)
        item["total"] = round_half_up(price * qty, 2)
    return items

def calculate_summary(items, vat_type):
    subtotal = sum(item["total"] for item in items)
    vat = subtotal * 0.11 if vat_type == "NORMAL" else 0
    total = subtotal + vat
    return {
        "subtotal": round_half_up(subtotal, 2),
        "vat": round_half_up(vat, 2),
        "total": round_half_up(total, 2),
    }
# def calculate_items(items, vendor_category):
#     for item in items:
#         # Pastikan data berupa angka
#         price_str = str(item.get("price", 0)).replace(',', '')
#         price = float(price_str)
#         qty = float(item.get("qty", 0))

#         # Logika Gross Up untuk Perorangan Jasa
#         if vendor_category == "PERORANGAN_JASA":
#             # Rumus Gross Up: Price / 0.975 (Asumsi PPh 2.5% atau sesuaikan persentase)
#             price = price / 0.975 
        
#         item["price"] = round(price, 2)
#         item["total"] = round(price * qty, 2)
#     return items



# def calculate_items(items, vendor_category):
#     for item in items:
#         # Karena kita sudah hapus koma di JS, ini sekarang akan berjalan lancar
#         price = float(item.get("price", 0)) 
#         qty = float(item.get("qty", 0))
        
#         # Logika perhitungan tetap sama
#         if vendor_category == "PERORANGAN_JASA":
#             price = price / 0.975 
            
#         item["price"] = round(price, 2)
#         item["total"] = round(price * qty, 2)
#     return items

# def calculate_summary(items, vat_type):
#     subtotal = sum(item["total"] for item in items)

#     # Logika VAT
#     # Jika VAT_TYPE adalah "NOL" atau "NON_PPN", maka VAT 0
#     if vat_type == "NORMAL":
#         vat = subtotal * 0.11
#     else:
#         vat = 0

#     total = subtotal + vat
#     return {
#         "subtotal": round(subtotal, 2),
#         "vat": round(vat, 2),
#         "total": round(total, 2)
#     }
