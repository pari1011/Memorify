from memory_engine import MemoryEngine

engine = MemoryEngine()

memories = engine.get_all_memories()

for memory in memories:
    print(memory)