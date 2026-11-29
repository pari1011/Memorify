from memory_engine import MemoryEngine

engine = MemoryEngine()

results = engine.semantic_search(
    "What system investigates unexpected increases in cloud infrastructure spending?"
)

for memory in results:
    print("\nProject:", memory["project"])
    print("Content:", memory["content"])
    print("Similarity:", memory["similarity"])