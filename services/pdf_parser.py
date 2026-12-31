import pdfplumber

class PDFParser:

    def extract_text(self, file_path):
        try:
            with pdfplumber.open(file_path) as pdf:
                text = ""
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                
                return text

        except Exception as e:
            print(f"Error saat membaca PDF: {e}")
            return ""