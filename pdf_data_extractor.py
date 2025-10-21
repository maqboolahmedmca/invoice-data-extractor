from pypdf import PdfReader
import util

def __init__(self):
    pass

def extract_text(pdf_path):
    util.validate_path(pdf_path)
    
    reader = PdfReader(pdf_path)
    
    if reader is None:
        raise ValueError("PDF Reader not loaded. ")

    text = ""
    for page in reader.pages:
        text += page.extract_text()
    
    return text