from memory_engine import MemoryEngine

engine = MemoryEngine()

# Test 1: Search across all projects
print("\n--- Global Keyword Search ---")

results = engine.search_memory("load balancing")

for memory in results:
    print(memory["project"], "-", memory["content"])
    print("Rank:", memory["rank"])
    print()


# Test 2: Search only within PulseMesh
print("\n--- PulseMesh Keyword Search ---")

results = engine.search_memory(
    "load balancing",
    "PulseMesh"
)

for memory in results:
    print(memory["project"], "-", memory["content"])
    print("Rank:", memory["rank"])
    print()