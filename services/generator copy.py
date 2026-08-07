import re
from datetime import datetime
from docxtpl import DocxTemplate
from docx import Document
# from services.generator import WordGenerator, format_with_currency
from docx.enum.text import WD_ALIGN_PARAGRAPH

def format_date(date_str):
    """
    Mengubah format '2026-07-05' menjadi '5 Juli 2026'
    """
    try:
        # Menangani input dari HTML5 Date Picker (YYYY-MM-DD)
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        # %-d untuk menghilangkan angka 0 di depan, %B untuk nama bulan (Indo)
        # Catatan: Jika locale sistem bukan Indo, kita pakai mapping sederhana
        months = ["", "Januari", "Februari", "Maret", "April", "Mei", "Juni", 
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        return f"{dt.day} {months[dt.month]} {dt.year}"
    except (ValueError, TypeError):
        return str(date_str)

# def format_with_currency(amount, currency):
#     # Menggunakan f-string untuk format ribuan dengan titik
#     # Contoh: 1000000 -> 1.000.000
#     formatted = f"{amount:,.0f}".replace(",", ".")
#     return f"{currency} {formatted}"

# def format_currency(value, currency="IDR"):
#     # Mengubah angka 1000000 menjadi "1.000.000"
#     formatted_num = f"{value:,.0f}".replace(",", ".")
#     return f"{currency} {formatted_num}"

class WordGenerator:
    def __init__(self, template_path="templates/PAF_3_fixed_2.docx"):
        self.template_path = template_path

    def _write_cell(self, cell, text, bold=False, align_right=False):
        cell.text = str(text)
        paragraph = cell.paragraphs[0]
        if align_right:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in paragraph.runs:
            run.font.name = 'Calibri'
            if bold:
                run.font.bold = True

    def generate(self, data):
        # 1. Format tanggal agar jadi '5 Juli 2026' sebelum di-render
        data["date"] = format_date(data.get("date", ""))
        
        # 2. Render variabel teks non-tabel
        doc = DocxTemplate(self.template_path)
        doc.render(data)
        temp_path = "output/temp_paf.docx"
        doc.save(temp_path)

        # 3. Proses Tabel
        final_doc = Document(temp_path)
        target_table = None
        for table in final_doc.tables:
            if len(table.rows) > 0 and "No" in table.rows[0].cells[0].text:
                target_table = table
                break
        
        if target_table:
            # Hapus semua baris setelah Header (index 0) agar bersih
            # Sisakan 1 baris kosong kalau perlu, atau hapus semuanya
            while len(target_table.rows) > 1:
                target_table._element.remove(target_table.rows[-1]._element)
            
            # Masukkan barang
            for item in data.get("items", []):
                row = target_table.add_row()
                self._write_cell(row.cells[0], item.get("no", ""))
                self._write_cell(row.cells[1], item.get("description", ""))
                self._write_cell(row.cells[2], item.get("part_no", ""))
                self._write_cell(row.cells[3], item.get("qty", ""))
                self._write_cell(row.cells[4], item.get("unit", ""))
                # self._write_cell(row.cells[5], f"IDR\t{idr_format(item.get('price', 0))}")
                # self._write_cell(row.cells[6], f"IDR\t{idr_format(item.get('total', 0))}")
                self._write_cell(row.cells[5], item.get("price", ""))
                self._write_cell(row.cells[6], item.get("total", ""))
            
            # Baris Total
            for label, value in [("SUB-TOTAL", data.get("subtotal")), ("VAT (11%)", data.get("vat")), ("TOTAL", data.get("total"))]:
                row = target_table.add_row()
                self._write_cell(row.cells[1], label, bold=True, align_right=True)
                self._write_cell(row.cells[6], value, bold=True)

        final_doc.save("output/hasil.docx")