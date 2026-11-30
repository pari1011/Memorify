
from database import execute_query
from embeddings import generate_embedding
from pgvector import Vector
class MemoryEngine:

    def add_memory(self, project, category, content, source):

      if not project.strip():raise ValueError("Project cannot be empty")
      if not category.strip(): raise ValueError("Category cannot be empty")
      if not content.strip():
        raise ValueError("Content cannot be empty")
      if not source.strip():
        raise ValueError("Source cannot be empty")
      embedding = generate_embedding(content)
      query = """
INSERT INTO memories (project, category, content, source, embedding)
VALUES (%s, %s, %s, %s, %s)
RETURNING id, project, category, content, source, created_at;
"""

      params = (project, category, content, source, embedding)

      result = execute_query(query, params, fetchone=True)

      memory = {
        "id": result[0],
        "project": result[1],
        "category": result[2],
        "content": result[3],
        "source": result[4],
        "created_at": result[5]
    }

      return memory
        



    
    def get_memory(self, memory_id):
         query = """
    SELECT id, project, category, content, source, created_at
    FROM memories
    WHERE id = %s;
    """

         result = execute_query(
        query,
        (memory_id,),
        fetchone=True
    )

         if result is None:
            return None

         memory = {
        "id": result[0],
        "project": result[1],
        "category": result[2],
        "content": result[3],
        "source": result[4],
        "created_at": result[5]
    }

         return memory

    def update_memory(self, memory_id, new_content):
        if not new_content.strip():
           raise ValueError("Content cannot be empty")
        embedding = Vector(generate_embedding(new_content))
        query = """
        UPDATE memories
        SET content = %s,
            embedding = %s
        WHERE id = %s
        RETURNING id;
    """

        result = execute_query(
        query,
        (new_content, embedding, memory_id),
        fetchone=True
    )
        return result is not None

    def delete_memory(self, memory_id):

         query = """
    DELETE FROM memories
    WHERE id = %s
    RETURNING id;
    """

         result = execute_query(
        query,
        (memory_id,),
        fetchone=True
    )

         return result is not None

    def search_memory(self, keyword, project=None):

         query = """
    SELECT
        id,
        project,
        category,
        content,
        source,
        created_at,
        ts_rank(
            to_tsvector('english', project || ' ' || category || ' ' || content),
            plainto_tsquery('english', %s)
        ) AS rank
    FROM memories
WHERE (%s::text IS NULL OR project ILIKE %s)
AND to_tsvector('english', project || ' ' || category || ' ' || content)
      @@ plainto_tsquery('english', %s)
    ORDER BY rank DESC
    LIMIT 5;
    """

         results = execute_query(
        query,
         (keyword, project, project, keyword)
    )

         memories = []

         for row in results:
              memories.append({
            "id": row[0],
            "project": row[1],
            "category": row[2],
            "content": row[3],
            "source": row[4],
            "created_at": row[5],
            "rank": float(row[6])
        })

         return memories
    def get_project_memories(self, project):

         query = """
    SELECT id, project, category, content, source, created_at
    FROM memories
    WHERE project ILIKE %s
    ORDER BY id DESC;
    """

         results = execute_query(
        query,
        (project,)
    )

         memories = []

         for result in results:
            memory = {
            "id": result[0],
            "project": result[1],
            "category": result[2],
            "content": result[3],
            "source": result[4],
            "created_at": result[5]
        }

            memories.append(memory)

         return memories
    def get_all_memories(self):
         query = """
    SELECT id, project, category, content, source, created_at
    FROM memories
    ORDER BY id DESC;
    """

         results = execute_query(query)

         memories = []

         for result in results:
            memory = {
            "id": result[0],
            "project": result[1],
            "category": result[2],
            "content": result[3],
            "source": result[4],
            "created_at": result[5]
        }
            memories.append(memory)
  
         return memories 

    def semantic_search(self, query_text, project=None):
        embedding = Vector(generate_embedding(query_text))
        query = """
SELECT
    id,
    project,
    category,
    content,
    source,
    created_at,
    1 - (embedding <=> %s) AS similarity
FROM memories
WHERE (%s::text IS NULL OR project ILIKE %s)
AND embedding IS NOT NULL
ORDER BY embedding <=> %s
LIMIT 5;
"""
        results = execute_query(
    query,
    (embedding, project, project, embedding)
)
        memories = []
        for row in results:
             memories.append({
        "id": row[0],
        "project": row[1],
        "category": row[2],
        "content": row[3],
        "source": row[4],
        "created_at": row[5],
        "similarity": float(row[6])
    })

        return memories

    def hybrid_search(self, query_text, project=None):
        semantic_results = self.semantic_search(query_text, project)
        keyword_results = self.search_memory(query_text, project)
        scores = {}
        memories = {}
        k = 60

    # Process semantic search results
        for rank, memory in enumerate(semantic_results, start=1):

             memory_id = memory["id"]

             scores[memory_id] = scores.get(memory_id, 0) + 1 / (k + rank)

             memories[memory_id] = memory

    # Process keyword search results
        for rank, memory in enumerate(keyword_results, start=1):

              memory_id = memory["id"]

              scores[memory_id] = scores.get(memory_id, 0) + 1 / (k + rank)

              memories[memory_id] = memory

    # Sort memories by their combined RRF score
        ranked_memories = sorted(
        memories.values(),
        key=lambda memory: scores[memory["id"]],
        reverse=True
    )

    # Attach final RRF score
        for memory in ranked_memories:
         memory["rrf_score"] = scores[memory["id"]]

        return ranked_memories[:5]
