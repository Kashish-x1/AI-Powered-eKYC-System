from preprocess import read_image, extract_id_card
img = read_image("data/01_raw_data/pan_2.jpg")

print("Image Loaded Successfully")

result = extract_id_card(img)

print(result)