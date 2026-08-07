import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.ai.ai_parser import AIParser
from services.ai.json_validator import JSONValidator
from services.ai.ai_normalizer import AINormalizer
from services.pdf_parser import PDFParser
from services.generator import WordGenerator as DocumentGenerator

# Inisialisasi semua komponen
parser = AIParser()
validator = JSONValidator()
normalizer = AINormalizer()
generator = DocumentGenerator()

def run_full_pipeline(file_path):
    print(f"\n--- Memproses: {file_path} ---")
    
    # 1. Parsing PDF ke Teks
    pdf = PDFParser()
    text = pdf.extract_text(file_path)
    
    # 2. AI Parsing (Gemini)
    raw_json = parser.extract(text)
    if not raw_json:
        print("Gagal di tahap AI Parser")
        return

    # 3. Validasi JSON
    validated = validator.validate(raw_json)
    
    # 4. Normalisasi Data
    final_json = normalizer.normalize(validated)
    
    print("FINAL JSON:")
    print(final_json)
    
    print("Berhasil diproses!")

# Jalankan pengujian
if __name__ == "__main__":
    # Tes satu file dulu
    run_full_pipeline("sample/QUOTATION-2.pdf")