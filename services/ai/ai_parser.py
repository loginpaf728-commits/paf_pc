import json
import os
import re # Tambahkan ini untuk membersihkan teks
from dotenv import load_dotenv
from google import genai
from services.ai.prompt import SYSTEM_PROMPT

load_dotenv()

class AIParser:
    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def extract(self, text: str):
        prompt = f"""
{SYSTEM_PROMPT}

Quotation Text:
{text}
"""

        try:
            response = self.client.models.generate_content(
                model="gemini-flash-latest", # Pastikan model up-to-date
                contents=prompt
            )
            
            content = response.text
            
            # --- TEKNIK PEMBERSIHAN ---
            # 1. Hapus markdown ```json dan ``` jika ada
            clean_json = re.sub(r'^```json\s*|\s*```$', '', content.strip(), flags=re.MULTILINE)
            
            return json.loads(clean_json)

        except Exception as e:
            print("AI Parse Error:", e)
            # Print ini membantu kamu melihat apa yang sebenarnya dikirim Gemini
            print("Raw Content from Gemini:", response.text if 'response' in locals() else "No response")
            return {}