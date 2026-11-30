from memory_extractor import extract_memories
from memory_engine import MemoryEngine
from memory_manager import process_memory
engine = MemoryEngine()
conversation = """
I am developing a project called CampusConnect.

The application is built using Django and React and Node Js.
It helps college students find and register for
technical workshops and events.

I implemented JWT-based authentication
for student login and registration and provided role based accesss control.

The application uses MongoDB to store
student profiles and event information.

I also added an email notification feature
that sends registration confirmations to students.
"""

result = extract_memories(conversation)

for memory in result.memories:

    
    response = process_memory(memory)
    print(response)

    