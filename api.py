from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from memory_engine import MemoryEngine

app = FastAPI()

engine = MemoryEngine()


class MemoryCreate(BaseModel):
    project: str = Field(min_length=1)
    category: str = Field(min_length=1)
    content: str = Field(min_length=1)
    source: str = Field(min_length=1)


class MemoryUpdate(BaseModel):
    content: str = Field(min_length=1)

@app.get("/")
def home():
    return {"message": "Welcome to Memorify!"}


@app.post("/memories", status_code=201)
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
    return engine.get_all_memories()

@app.get("/memories/search")
def search_memories(keyword: str):

    results = engine.search_memory(keyword)

    return {
        "keyword": keyword,
        "results": results,
        "count": len(results)
    }

@app.get("/memories/semantic-search")
def semantic_search_memories(query: str):
    return engine.semantic_search(query)

@app.get("/memories/hybrid-search")
def hybrid_search_memories(query: str):
    return engine.hybrid_search(query)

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

    try:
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

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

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

@app.get("/memories/project/{project}")
def get_project_memories(project: str):

    results = engine.get_project_memories(project)

    return {
        "project": project,
        "results": results,
        "count": len(results)
    }