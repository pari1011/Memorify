
from document_search import search_documents

results = search_documents(
    query_text="How does Memorify remember changes made to a project?",
    project="Memorify"
)

for result in results:

    print("\nProject:", result[1])
    print("File:", result[2])
    print("Chunk:", result[3])
    print("Content:", result[4])
    print("Similarity:", result[5])
