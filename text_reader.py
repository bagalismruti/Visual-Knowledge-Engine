# text_reader.py - Reads text from images
import pytesseract
from PIL import Image
import os
import tempfile

# Set Tesseract path (Change this if needed)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def read_image_text(image_path):
    """
    Read text from image file
    """
    try:
        # Open image
        img = Image.open(image_path)
        
        # Convert to grayscale for better OCR
        img = img.convert('L')
        
        # Extract text
        text = pytesseract.image_to_string(img)
        
        # Basic cleaning
        text = ' '.join(text.split())
        
        return text
        
    except Exception as e:
        return f"Error reading image: {str(e)}"

def clean_text(text):
    """
    Clean OCR text
    """
    if not text:
        return ""
    
    # Fix common OCR errors
    fixes = {
        "pholosynthesis": "photosynthesis",
        "pholosynthesi": "photosynthesis",
        "chlor oplast": "chloroplast",
        "chloroplasts": "chloroplasts",
        "moléctiles": "molecules",
        "tinker": "water",
        "con you": "can you",
        "prodizds": "products",
        "prodizcl": "product",
        "136 reaction": "The process",
        "11.3": "",
        "wheredoes": "where does",
        "ATPand": "ATP and",
        "NADPHIn": "NADPH in",
        "lightreactions": "light reactions",
        "darkreactions": "dark reactions",
    }
    
    for wrong, correct in fixes.items():
        text = text.replace(wrong, correct)
    
    return text