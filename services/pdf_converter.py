import subprocess
import os


def convert_docx_to_pdf(docx_path):
    output_dir = os.path.dirname(docx_path)

    subprocess.run([
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        output_dir,
        docx_path
    ])

    pdf_path = docx_path.replace(".docx", ".pdf")

    return pdf_path