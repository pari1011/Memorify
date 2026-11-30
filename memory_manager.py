from pydantic import BaseModel
from typing import Literal, Optional
import os
from dotenv import load_dotenv
from google import genai
from memory_engine import MemoryEngine


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
engine = MemoryEngine()
class MemoryDecision(BaseModel):
    action: Literal["NEW", "DUPLICATE", "UPDATE"]
    existing_memory_id: Optional[int] = None
    updated_content: Optional[str] = None


def decide_memory(new_memory, existing_memories):

    prompt = f"""
You are an intelligent memory management system.

Your task is to compare a newly extracted memory
with existing memories and decide what action to take.

NEW MEMORY:
{new_memory}

EXISTING MEMORIES:
{existing_memories}

Choose exactly one action:

1. NEW:
The information is genuinely new and does not replace
or duplicate an existing memory.

2. DUPLICATE:
The same information is already stored.
Do not create another copy.

3. UPDATE:
The new information explicitly changes or replaces
an existing memory.

IMPORTANT RULES:
- Do not assume that related facts are duplicates.
- Do not update a memory merely because the topics are similar.
- Only choose UPDATE when the new information clearly
  changes or replaces an existing fact.
- If uncertain, choose NEW.
- Only select an existing_memory_id from the supplied memories.
- For NEW, existing_memory_id and updated_content must be null.
- For DUPLICATE, updated_content must be null.
- For UPDATE, provide the ID and the complete revised content.
"""

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": MemoryDecision.model_json_schema()
        }
    )

    return MemoryDecision.model_validate_json(response.output_text)


def validate_decision(decision, existing_memories):

    candidate_ids = {
        memory["id"] for memory in existing_memories
    }

    if decision.action == "NEW":
        return (
            decision.existing_memory_id is None
            and decision.updated_content is None
        )

    if decision.existing_memory_id not in candidate_ids:
        return False

    if decision.action == "DUPLICATE":
        return decision.updated_content is None

    if decision.action == "UPDATE":
        return bool(
            decision.updated_content
            and decision.updated_content.strip()
        )

    return False
def process_memory(memory, source="chat_conversation"):

    existing_memories = engine.hybrid_search(
        memory.content,
        memory.project
    )

    # No related memories found
    if not existing_memories:
        return engine.add_memory(
            project=memory.project,
            category=memory.category,
            content=memory.content,
            source=source
        )

    # Ask Gemini to compare
    decision = decide_memory(
        memory.model_dump(),
        existing_memories
    )

    # Validate Gemini's decision
    if not validate_decision(decision, existing_memories):
        raise ValueError("Invalid memory decision from LLM")

    # Handle NEW
    if decision.action == "NEW":
        return engine.add_memory(
            project=memory.project,
            category=memory.category,
            content=memory.content,
            source=source
        )

    # Handle DUPLICATE
    if decision.action == "DUPLICATE":
        return {
            "action": "DUPLICATE",
            "memory_id": decision.existing_memory_id
        }

    # Handle UPDATE
    if decision.action == "UPDATE":
        engine.update_memory(
            decision.existing_memory_id,
            decision.updated_content
        )

        return {
            "action": "UPDATE",
            "memory_id": decision.existing_memory_id,
            "content": decision.updated_content
        }