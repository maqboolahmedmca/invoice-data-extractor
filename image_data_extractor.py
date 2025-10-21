import pytesseract
from PIL import Image
import util

def __init__(self):
    pass

def extract_text(image_path):
    util.validate_path(image_path)
    
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text