from ocr_engine import extract_text
from postprocess import extract_information

text = extract_text(
    "data/02_intermediate_data/contour_id.jpg"
)

print("OCR Output:")
print(text)

info = extract_information(text)

print("\nExtracted Info:")
print(info)