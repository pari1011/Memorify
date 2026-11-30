from memory_engine import MemoryEngine

engine = MemoryEngine()

results = engine.hybrid_search(
    "What system investigates unexpected increases in cloud infrastructure spending?", "CostDetective"
)

for memory in results:
    print("\nProject:", memory["project"])
    print("Content:", memory["content"])
    print("RRF Score:", memory["rrf_score"])