

from mcp.server import MCPServer
from memory_engine import MemoryEngine
from memory_manager import process_memory
from memory_extractor import ExtractedMemory


mcp = MCPServer(
    name="Memorify",
    instructions="A project-aware persistent memory server for AI applications."
)

engine = MemoryEngine()


@mcp.tool()
def search_memories(query: str, project: str | None = None) -> list[dict]:
    """
    Search stored memories using hybrid search.

    Optionally restrict the search to a particular project.
    """

    results = engine.hybrid_search(
        query_text=query,
        project=project
    )

    return results


@mcp.tool()
def add_memory(
    project: str,
    category: str,
    content: str
) -> dict:
    """
    Intelligently store a memory by checking for duplicates
    and deciding whether to insert, update, or skip it.
    """

    memory = ExtractedMemory(
        project=project,
        category=category,
        content=content
    )

    result = process_memory(
        memory,
        source="mcp"
    )

    return result



@mcp.tool()
def get_project_memories(project: str) -> list[dict]:
    """
    Retrieve all memories associated with a project.
    """

    results = engine.get_project_memories(project)

    return results

@mcp.tool()
def update_memory(memory_id: int, new_content: str) -> dict:
    """
    Update the content of an existing memory.
    """

    success = engine.update_memory(
        memory_id=memory_id,
        new_content=new_content
    )

    return {
        "success": success,
        "memory_id": memory_id
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
