import os
import shutil
import subprocess
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from docxtpl import DocxTemplate, InlineImage
from docx import Document
from docx.shared import Mm, Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_TAB_ALIGNMENT

def format_date(date_str):
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        months = [
            "", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]
        return f"{dt.day} {months[dt.month]} {dt.year}"
    except (ValueError, TypeError):
        return str(date_str)

def format_amount(amount, currency="IDR"):
    currency = (currency or "IDR").upper()
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return str(amount)

    if currency == "USD":
        return f"{amount:,.2f}"
    else:
        return f"{amount:,.0f}".replace(",", ".")

class WordGenerator:
    def __init__(self, template_path="templates/PAF_Form_fixed.docx"):
        self.template_path = template_path

    def _write_cell(self, cell, text, bold=False, alignment=WD_ALIGN_PARAGRAPH.LEFT):
        cell.text = str(text)
        paragraph = cell.paragraphs[0]
        paragraph.alignment = alignment
        for run in paragraph.runs:
            run.font.name = 'Calibri'
            if bold:
                run.font.bold = True

    def _write_price_cell(self, cell, currency, amount, bold=False):
        cell.text = ""
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        paragraph.paragraph_format.left_indent = Cm(0)
        paragraph.paragraph_format.right_indent = Cm(0)

        width = cell.width or Cm(3.0)
        # Kurangi margin kiri+kanan sel (~0.38 cm) + buffer agar angka tidak keluar garis tabel
        tab_pos = max(width - Cm(0.45), Cm(1.5))
        tab_stops = paragraph.paragraph_format.tab_stops
        tab_stops.clear_all()
        tab_stops.add_tab_stop(tab_pos, WD_TAB_ALIGNMENT.RIGHT)

        formatted_price = format_amount(amount, currency)
        run = paragraph.add_run(f"{currency}\t{formatted_price}")
        run.font.name = 'Calibri'
        run.font.size = Pt(9) if len(formatted_price) >= 10 else Pt(10)
        if bold:
            run.font.bold = True

    def _find_table_rows(self, target_table):
        """
        Cari baris-baris penting di tabel item berdasarkan isi teksnya,
        bukan index hardcode. Jadi kalau template berubah (nambah/ngurangin
        baris kosong), kode ini tetap nemu posisi yang benar.
        """
        header_end = None
        subtotal_idx = None
        vat_idx = None
        total_idx = None

        for i, row in enumerate(target_table.rows):
            cell0 = row.cells[0].text.strip()
            row_text = " ".join(c.text.strip() for c in row.cells)

            # baris header terakhir = baris terakhir yang masih punya "No"
            # di kolom pertama (menangani kasus header 1 atau 2 baris)
            if cell0 == "No":
                header_end = i

            if "SUB-TOTAL" in row_text and subtotal_idx is None:
                subtotal_idx = i
            elif "VAT" in row_text and vat_idx is None:
                vat_idx = i
            elif row_text.strip() == "TOTAL" and total_idx is None:
                total_idx = i

        if header_end is None:
            raise ValueError("Header kolom 'No' tidak ditemukan pada tabel item di template Word.")

        first_item_row = header_end + 1
        return first_item_row, subtotal_idx, vat_idx, total_idx

    def generate(self, data):
        # 1. Format tanggal agar jadi '5 Juli 2026' sebelum di-render
        data["date"] = format_date(data.get("date", ""))
        doc = DocxTemplate(self.template_path)
        for i in range(1, 5):
            key = f"sign_person_{i}"
            sign_path = data.get(key)

            if sign_path and Path(sign_path).exists():
                data[key] = InlineImage(
                    doc,
                    sign_path,
                    width=Mm(40)  # batas tinggi biar gak nabrak row height yang udah di-fix di Word
                )
            else:
                data[key] = ""

        # NOTE: template sekarang murni statis (nggak ada lagi {%tr for/endfor%}
        # atau {{item.xxx}} di tabel item). Jadi "items" di sini nggak dipakai
        # oleh docxtpl saat render -- dia cuma dipakai nanti di bagian
        # python-docx post-processing di bawah. docxtpl aman-aman aja walau
        # ada context key yang nggak dipakai.
        doc.render(data)
        output_dir = "/tmp/output" if os.environ.get("VERCEL") else "output"
        os.makedirs(output_dir, exist_ok=True)
        temp_path = os.path.join(output_dir, "temp_paf.docx")
        doc.save(temp_path)

        # 3. Proses Tabel
        final_doc = Document(temp_path)
        target_table = None
        for table in final_doc.tables:
            if len(table.rows) > 0 and table.rows[0].cells[0].text.strip() == "No":
                target_table = table
                break

        if target_table:
            first_item_row, subtotal_idx, vat_idx, total_idx = self._find_table_rows(target_table)

            # jumlah baris kosong yang tersedia di antara header dan SUB-TOTAL
            max_items = subtotal_idx - first_item_row

            items = data.get("items", [])
            if len(items) > max_items:
                # Tambah baris otomatis dengan menduplikasi baris item terakhir sebelum SUB-TOTAL
                extra_rows = len(items) - max_items
                template_tr = target_table.rows[subtotal_idx - 1]._tr
                subtotal_tr = target_table.rows[subtotal_idx]._tr
                for _ in range(extra_rows):
                    new_tr = deepcopy(template_tr)
                    subtotal_tr.addprevious(new_tr)
                first_item_row, subtotal_idx, vat_idx, total_idx = self._find_table_rows(target_table)

            for i, item in enumerate(items):
                row = target_table.rows[first_item_row + i]

                self._write_cell(row.cells[0], item.get("no", ""), alignment=WD_ALIGN_PARAGRAPH.CENTER)
                self._write_cell(row.cells[1], item.get("description", ""))
                self._write_cell(row.cells[2], item.get("part_no", ""))
                self._write_cell(row.cells[3], item.get("qty", ""), alignment=WD_ALIGN_PARAGRAPH.CENTER)
                self._write_cell(row.cells[4], item.get("unit", ""), alignment=WD_ALIGN_PARAGRAPH.CENTER)

                self._write_price_cell(
                    row.cells[5],
                    item.get("currency", "IDR"),
                    item.get("price", 0)
                )

                self._write_price_cell(
                    row.cells[6],
                    item.get("currency", "IDR"),
                    item.get("total", 0)
                )

            # =========================
            # Isi Baris Total
            # Label "SUB-TOTAL" / "VAT (11%)" / "TOTAL" udah statis di
            # template (kolom Description), jadi cukup isi nilainya aja
            # di kolom Total Amount (index 6) -- ini juga yang bikin
            # alignment currency-kiri/angka-kanan konsisten sama baris item.
            # =========================
            currency = data.get("currency", "IDR")

            self._write_price_cell(
                target_table.rows[subtotal_idx].cells[6],
                currency,
                data.get("subtotal"),
                bold=True
            )
            self._write_price_cell(
                target_table.rows[vat_idx].cells[6],
                currency,
                data.get("vat"),
                bold=True
            )
            self._write_price_cell(
                target_table.rows[total_idx].cells[6],
                currency,
                data.get("total"),
                bold=True
            )

        output_dir = "/tmp/output" if os.environ.get("VERCEL") else "output"
        os.makedirs(output_dir, exist_ok=True)
        final_doc.save(os.path.join(output_dir, "hasil.docx"))

def convert_docx_to_pdf(docx_path):
    output_dir = os.path.dirname(docx_path)
    soffice_bin = (
        shutil.which("soffice")
        or shutil.which("libreoffice")
        or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    )
    subprocess.run([
        soffice_bin,
        "--headless",
        "--norestore",
        "--nofirststartwizard",
        "--convert-to",
        "pdf",
        "--outdir",
        output_dir,
        docx_path
    ])
    return docx_path.replace(".docx", ".pdf")