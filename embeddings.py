
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_embedding(text):
    formatted_text = f"title: none | text: {text}"

    result = client.models.embed_content(
        model="gemini-embedding-2",
        contents=formatted_text,
        config=types.EmbedContentConfig(
            output_dimensionality=768
        )
    )

    embedding = result.embeddings[0].values

    return embedding
