import os
import shutil
import subprocess


def _get_soffice_bin():
    return (
        shutil.which("soffice")
        or shutil.which("libreoffice")
        or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    )


def convert_docx_to_pdf(docx_path):
    output_dir = os.path.dirname(docx_path)

    subprocess.run([
        _get_soffice_bin(),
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
