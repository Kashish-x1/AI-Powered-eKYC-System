from ocr_engine import extract_text

text = extract_text(
    "data/02_intermediate_data/contour_id.jpg"
)

print(text)