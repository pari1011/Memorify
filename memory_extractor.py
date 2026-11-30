from pydantic import BaseModel
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


class ExtractedMemory(BaseModel):
    project: str
    category: str
    content: str


class MemoryExtraction(BaseModel):
    memories: list[ExtractedMemory]

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_memories(conversation):

    prompt = f"""
    You are a memory extraction system.

    Analyze the conversation and extract useful,
    durable project-related information.

    For every memory, identify:
    - project
    - category
    - content

    Rules:
    - Extract only information explicitly stated.
    - Do not invent or assume facts.
    - Ignore greetings and temporary statements.
    - Split distinct facts into separate memories.
    - If no useful information exists, return an empty memories list.

    Conversation:
    {conversation}
    """

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": MemoryExtraction.model_json_schema()
        }
    )

    return MemoryExtraction.model_validate_json(
        response.output_text
    )
