from face_verification import get_face_embeddings

embedding = get_face_embeddings(
    "data/faces/bibek_face.jpg"
)

print(type(embedding))
print("Length:", len(embedding))

print("\nFirst 10 values:")
print(embedding[:10])