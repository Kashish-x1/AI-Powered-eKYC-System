import cv2
from preprocess import read_image
from face_verification import detect_and_extract_face

img = read_image("data/01_raw_data/pan_2.jpg")

face_path = detect_and_extract_face(img)

print("Extracted Face Path:")
print(face_path)