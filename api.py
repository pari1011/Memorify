from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from storage import load_memories
from memory_engine import MemoryEngine

app = FastAPI()

engine = MemoryEngine()


class MemoryCreate(BaseModel):
    project: str
    category: str
    content: str
    source: str

class MemoryUpdate(BaseModel):
    content: str
@app.get("/")
def home():
    return {"message": "Welcome to Memorify!"}


@app.post("/memories")
def create_memory(memory: MemoryCreate):

    try:
        result = engine.add_memory(
            project=memory.project,
            category=memory.category,
            content=memory.content,
            source=memory.source
        )

        return {
            "message": "Memory created successfully",
            "memory": result
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

@app.get("/memories")
def get_all_memories():
    data = load_memories()
    return data

@app.get("/memories/{memory_id}")
def get_memory(memory_id: int):

    result = engine.get_memory(memory_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Memory not found"
        )

    return result

@app.put("/memories/{memory_id}")
def update_memory(memory_id: int, memory: MemoryUpdate):

    result = engine.update_memory(
        memory_id=memory_id,
        new_content=memory.content
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Memory not found"
        )

    updated_memory = engine.get_memory(memory_id)

    return {
        "message": "Memory updated successfully",
        "memory": updated_memory
    }

@app.delete("/memories/{memory_id}")
def delete_memory(memory_id: int):

    result = engine.delete_memory(memory_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Memory not found"
        )

    return {
        "message": "Memory deleted successfully",
        "memory_id": memory_id
    }