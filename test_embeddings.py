from embeddings import generate_embedding

text = "PulseMesh uses Round Robin to distribute requests across servers."

embedding = generate_embedding(text)

print("Embedding:", embedding)
print("Number of dimensions:", len(embedding))