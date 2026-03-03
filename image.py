from PIL import Image
import pytesseract

# If using Windows, set the path to tesseract.exe (change path if installed somewhere else)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load your image
image_path = r"F:\stock-market\Scripts\WhatsApp Image 2025-08-13 at 3.41.55 PM.jpeg"
image = Image.open(image_path)

# Extract text from image
text = pytesseract.image_to_string(image)

# Print result
print("Extracted Text:\n")
print(text)
