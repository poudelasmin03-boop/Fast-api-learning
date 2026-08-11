from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
image = Image.open('image.png')

readImage = pytesseract.image_to_string(image)
print(readImage)