from docxtpl import DocxTemplate, InlineImage
from docx.shared import Mm
from pathlib import Path

# Template Word
doc = DocxTemplate("ttd.docx")

# Path gambar
image_path = "output/sign_copy/1.png"

if Path(image_path).exists():
    sign = InlineImage(doc, image_path, width=Mm(30))
else:
    sign = "Gambar tidak ditemukan"

context = {
    "signature": sign
}

doc.render(context)
doc.save("hasil_test.docx")

print("Selesai!")