import pdfplumber

pdf_path = "sample/pqh2601516.pdf"

all_text = ""

with pdfplumber.open(pdf_path) as pdf:
    print(f"Jumlah halaman: {len(pdf.pages)}")

    for i, page in enumerate(pdf.pages):
        print(f"\n========== HALAMAN {i+1} ==========\n")

        text = page.extract_text()

        if text:
            print(text)
            all_text += text + "\n"

with open("hasil.txt", "w", encoding="utf-8") as f:
    f.write(all_text)
    
print("\n==============================")
print("SELESAI")