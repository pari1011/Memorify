from database import get_connection
from embeddings import generate_embedding

text = "PulseMesh uses Round Robin to distribute incoming requests across backend servers."

# Generate embedding using Gemini
embedding = generate_embedding(text)

# Connect to PostgreSQL
connection = get_connection()
cursor = connection.cursor()

# Insert memory and its embedding
query = """
INSERT INTO memories (project, category, content, source, embedding)
VALUES (%s, %s, %s, %s, %s)
RETURNING id;
"""

cursor.execute(
    query,
    ("PulseMesh", "Architecture", text, "embedding_test", embedding)
)

memory_id = cursor.fetchone()[0]

connection.commit()

print("Memory ID:", memory_id)
print("Embedding dimensions:", len(embedding))

cursor.close()
connection.close()