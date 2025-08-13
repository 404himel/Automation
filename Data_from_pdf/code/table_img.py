from pdf2image import convert_from_path

pages = convert_from_path('/home/himel/Documents/Data_from_pdf/books/1-s2.0-S2949719124000177-main.pdf', dpi=300, first_page=7, last_page=7)
pages[0].save('page7.png', 'PNG')
import pytesseract
from PIL import Image

img = Image.open('page7.png')

# Simple OCR (no table structure)
text = pytesseract.image_to_string(img)
print(text)
