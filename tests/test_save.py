import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from services.quotation_service import save_quotation


data = {
    "vendor": "PT YONMING MARKETING INDONESIA",
    "quotation_no": "IDJKTQUO2606-18732",
    "date": None,
    "subtotal": 2500000,
    "vat": 275000,
    "total": 2775000,
    "items": [
        {
            "code": "LABOUR CHARGE",
            "description": "JASA GENERAL CHECKING",
            "quantity": 1,
            "unit": "UNIT",
            "unit_price": 2500000,
            "discount": 0,
            "total": 2500000
        }
    ]
}


id = save_quotation(data)

print("Saved ID:", id)