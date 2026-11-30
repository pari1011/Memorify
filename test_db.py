from memory_engine import MemoryEngine

engine = MemoryEngine()

results = engine.search_memory("round robin")

for memory in results:
    print("\nProject:", memory["project"])
    print("Content:", memory["content"])
    print("Rank:", memory["rank"])