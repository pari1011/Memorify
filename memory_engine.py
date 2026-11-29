
from database import execute_query

class MemoryEngine:

    def add_memory(self, project, category, content, source):

      if not project.strip():raise ValueError("Project cannot be empty")
      if not category.strip(): raise ValueError("Category cannot be empty")
      if not content.strip():
        raise ValueError("Content cannot be empty")
      if not source.strip():
        raise ValueError("Source cannot be empty")
      query = """
      INSERT INTO memories (project, category, content, source)
      VALUES (%s, %s, %s, %s)
       RETURNING id, project, category, content, source, created_at;
       """

      params = (project, category, content, source)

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

        query = """
          UPDATE memories
          SET content = %s
          WHERE id = %s
          RETURNING id;
         """

        result = execute_query(
        query,
        (new_content, memory_id),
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

    def search_memory(self, keyword):

         query = """
    SELECT id, project, category, content, source, created_at
    FROM memories
    WHERE project ILIKE %s
       OR category ILIKE %s
       OR content ILIKE %s
    ORDER BY id DESC;
    """

         search_term = f"%{keyword}%"

         results = execute_query(
        query,
        (search_term, search_term, search_term)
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