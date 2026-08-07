from services.pdf_parser import PDFParser
from services.parsers.vendor_parser import VendorParser
from services.parsers.header_parser import HeaderParser
from services.parsers.amount_parser import AmountParser
from services.parsers.item_parser import ItemParser
from services.ai.ai_parser import AIParser
from services.ai.json_validator import JSONValidator
from services.ai.ai_normalizer import AINormalizer


class QuotationParser:

    def __init__(self):
        self.pdf = PDFParser()
        self.ai = AIParser()
        self.normalizer = AINormalizer()

    def parse(self, pdf_path):
        text = self.pdf.extract_text(pdf_path)

        print("=== EXTRACTED TEXT LENGTH:", len(text) if text else 0, "===")
        print(repr(text[:300]) if text else "Teks kosong")

        if not text or len(text.strip()) == 0:
            print("=== ERROR: Teks gagal diekstrak atau kosong ===")
            return None

        data = {
            "vendor": VendorParser.extract(text),
            "quotation_no": HeaderParser.extract_quotation(text),
            "date": HeaderParser.extract_date(text),
            "subtotal": AmountParser.extract_subtotal(text),
            "vat": AmountParser.extract_vat(text),
            "total": AmountParser.extract_total(text),
            "items": ItemParser.extract(text)
        }

        required = ["vendor", "quotation_no", "subtotal", "vat", "total"]

        if any(data.get(key) is None for key in required):
            print("Regex parser incomplete. Trying AI...")
            ai_result = self.ai.extract(text)

            if ai_result:
                for key, value in ai_result.items():
                    if key == "items":
                        if not data.get("items") and value:
                            data["items"] = value
                    elif data.get(key) is None:
                        data[key] = value

        data = self.normalizer.normalize(data)
        return JSONValidator.validate(data)