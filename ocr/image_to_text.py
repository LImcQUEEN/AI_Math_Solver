import cv2
import pytesseract
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def preprocess_image(image_path):
    img = cv2.imread(image_path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    thresh = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )
    return thresh

def extract_text(image_path):
    processed = preprocess_image(image_path)

    config = "--psm 6 -c tessedit_char_whitelist=0123456789+-=*/().xX^"
    text = pytesseract.image_to_string(processed, config=config)

    return text.strip()

if __name__ == "__main__":
    print(extract_text("test_math.jpg"))
