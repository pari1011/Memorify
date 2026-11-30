from memory_engine import MemoryEngine

engine = MemoryEngine()

results=engine.semantic_search(
    "load balancing algorithms",
    "PulseMesh"
)

for memory in results:
    print("\nProject:", memory["project"])
    print("Content:", memory["content"])
    print("Similarity:", memory["similarity"])