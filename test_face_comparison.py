from face_verification import face_comparison

result = face_comparison(
    image1_path="data/faces/bibek_face.jpg",
    image2_path="data/faces/bibek_face2.jpg"
)

print("Verification Result:")
print(result)