from memory_extractor import extract_memories
from memory_engine import MemoryEngine

engine = MemoryEngine()
conversation = """
I am developing DeployFlow, a CI/CD automation
platform.

It uses GitHub Actions to run automated tests
whenever new code is pushed.

I use Docker containers to package applications
and ensure consistent deployment environments.

The platform checks application health after
deployment and reports failures.
"""

result = extract_memories(conversation)

for memory in result.memories:

    saved_memory = engine.add_memory(
        project=memory.project,
        category=memory.category,
        content=memory.content,
        source="chat_conversation"
    )

    print("\nSaved memory:", saved_memory)