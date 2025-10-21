from openai import OpenAI
import os
from pypdf import PdfReader
from dotenv import load_dotenv

# ============= CONFIG =============
load_dotenv()
api_key = os.environ.get("API_KEY")
# =================================

def generate_invoice_json_from_openai(model, prompt_text):
    client = OpenAI(api_key=api_key)
    response = client.responses.create(
        model=model,
        input=prompt_text
    )
    return response.output_text
