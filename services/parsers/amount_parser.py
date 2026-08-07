import re

class AmountParser:

    @staticmethod
    def clean(value):
        if not value:
            return None
        value = str(value).strip().replace(" ", "")

        # Hilangkan karakter selain digit, koma, titik
        value = re.sub(r"[^\d.,]", "", value)

        # Format Indonesia: titik = ribuan, koma = desimal (atau sebaliknya)
        if "," in value and "." in value:
            # asumsi yang di belakang adalah desimal
            if value.rfind(",") > value.rfind("."):
                value = value.replace(".", "").replace(",", ".")
            else:
                value = value.replace(",", "")
        elif "," in value:
            # koma sebagai desimal jika cuma 2 digit di belakang, else ribuan
            if len(value.split(",")[-1]) == 2:
                value = value.replace(",", ".")
            else:
                value = value.replace(",", "")
        elif value.count(".") > 1:
            # lebih dari satu titik -> semua titik ribuan kecuali yang terakhir
            parts = value.split(".")
            if len(parts[-1]) == 2:
                value = "".join(parts[:-1]) + "." + parts[-1]
            else:
                value = "".join(parts)

        try:
            return float(value)
        except ValueError:
            return None

    @classmethod
    def _extract(cls, pattern, text):
        # Batasi jarak keyword -> angka maksimal ~40 karakter, TANPA lompat baris
        match = re.search(pattern, text, re.IGNORECASE)
        return cls.clean(match.group(1)) if match else None

    @classmethod
    def extract_subtotal(cls, text):
        return cls._extract(r"(?:BRUTO|SUB\s*TOTAL|SUBTOTAL)[^\d\n]{0,40}([\d.,]+\d)", text)

    @classmethod
    def extract_vat(cls, text):
        return cls._extract(r"(?:PPN|VAT|TAX)[^\d\n]{0,40}([\d.,]+\d)", text)

    @classmethod
    def extract_total(cls, text):
        return cls._extract(r"(?:GRAND\s*TOTAL|TOTAL)[^\d\n]{0,40}([\d.,]+\d)", text)