import hashlib
import json
import os
from services.pdf_parser import PDFParser
from services.parsers.vendor_parser import VendorParser
from services.parsers.header_parser import HeaderParser
from services.parsers.amount_parser import AmountParser
from services.parsers.item_parser import ItemParser
from services.ai.ai_parser import AIParser
from services.ai.json_validator import JSONValidator
from services.ai.ai_normalizer import AINormalizer


CACHE_DIR = "/tmp/uploads" if os.environ.get("VERCEL") else "uploads"
CACHE_FILE = os.path.join(CACHE_DIR, ".parse_cache.json")


class QuotationParser:

    def __init__(self):
        self.pdf = PDFParser()
        self.ai = AIParser()
        self.normalizer = AINormalizer()
        self._cache = self._load_cache()

    def _load_cache(self):
        if os.path.exists(CACHE_FILE):
            try:
                with open(CACHE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def _save_cache(self):
        try:
            os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(self._cache, f, ensure_ascii=False)
        except Exception as e:
            print("Cache save warning:", e)

    def _file_hash(self, pdf_path):
        sha256 = hashlib.sha256()
        with open(pdf_path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                sha256.update(chunk)
        return sha256.hexdigest()

    def parse(self, pdf_path):
        # 1. Cek cache berdasarkan hash isi file PDF
        file_hash = self._file_hash(pdf_path)
        if file_hash in self._cache:
            print(f"=== CACHE HIT: {pdf_path} ({file_hash[:8]}) ===")
            return self._cache[file_hash]

        # 2. Ekstrak teks dari PDF
        text = self.pdf.extract_text(pdf_path)

        print("=== EXTRACTED TEXT LENGTH:", len(text) if text else 0, "===")
        if not text or len(text.strip()) == 0:
            print("=== ERROR: Teks gagal diekstrak atau kosong ===")
            return None

        # 3. Coba regex parser terlebih dahulu (cepat & tanpa biaya API)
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

        # 4. Fallback ke Gemini AI hanya jika ada field wajib yang kosong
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
        result = JSONValidator.validate(data)

        # 5. Simpan hasil ke cache (hanya jika tidak kosong)
        if result:
            self._cache[file_hash] = result
            self._save_cache()

        return result
