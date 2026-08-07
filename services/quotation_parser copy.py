import re
from services.pdf_parser import PDFParser

class QuotationParser:

    def __init__(self):
        self.pdf = PDFParser()

    def parse(self, pdf_path):
        text = self.pdf.extract_text(pdf_path)
        date_requestor = self.find_date_with_regex(text)
        data = {
            "vendor": self.extract_vendor(text),
            "quotation_no": self.extract_quotation(text),
            "date": self.extract_date(text),
            "subtotal": self.extract_subtotal(text),
            "vat": self.extract_vat(text),
            "total": self.extract_total(text),
            "items": self.extract_items(text)
        }
        return data

    def extract_vendor(self, text):
        match = re.search(r"PT\.\s+.+", text)
        if match:
            return match.group().strip()
        return None

    def extract_quotation(self, text):
        match = re.search(r"Quotation No\s*:\s*([A-Z0-9]+)", text)
        if match:
            return match.group(1)
        return None

    def extract_date(self, text):
        match = re.search(r"Date\s*:\s*(\d{2}/\d{2}/\d{4})", text)
        if match:
            return match.group(1)
        return None

    def extract_subtotal(self, text):
        match = re.search(r"BRUTO\s+RP\s+([\d,]+\.\d+)", text)
        if match:
            return float(match.group(1).replace(",",""))
        return None

    def extract_vat(self, text):
        match = re.search(r"PPN\s+RP\s+([\d,]+\.\d+)", text)
        if match:
            return float(match.group(1).replace(",",""))
        return None

    def extract_total(self, text):
        match = re.search(r"TOTAL\s+RP\s+([\d,]+\.\d+)", text)
        if match:
            return float(match.group(1).replace(",",""))
        return None

    # --- PERBAIKAN INDENTASI DIMULAI DI SINI ---
    def extract_items(self, text):
        items = []
        lines = text.split("\n")

        for line in lines:
            if not re.match(r"^\d+\s", line):
                continue

            tokens = line.split()

            # Skip kalau bukan baris item
            if len(tokens) < 6:
                continue

            try:
                # Buang kolom stok/QOH paling belakang
                tokens = tokens[:-1]

                total = self.clean_money(tokens.pop())
                price = self.clean_money(tokens.pop())

                unit = tokens.pop()
                qty = int(tokens.pop())

                no = int(tokens.pop(0))
                part_no = tokens.pop(0)

                description = " ".join(tokens)

                item = {
                    "no": no,
                    "part_no": part_no,
                    "description": description,
                    "qty": qty,
                    "unit": unit,
                    "price": price,
                    "total": total
                }

                items.append(item)

            except Exception as e:
                print(f"Skip line: {line}")
                print(e)

        return items
    
    def clean_money(self, value):
        value = value.replace(",", "")
        return int(float(value))