from storage import load_memories, save_memories


class MemoryEngine:

    def add_memory(self, project, category, content, source):
        
        # Load existing memories
        data = load_memories()

        memories = data["memories"]

        # Generate unique ID
        if memories:
            new_id = max(memory["id"] for memory in memories) + 1
        else:
            new_id = 1
        if not project.strip(): raise ValueError("Project cannot be empty")
        if not category.strip():raise ValueError("Category cannot be empty")
        if not content.strip():raise ValueError("Content cannot be empty")
        if not source.strip(): raise ValueError("Source cannot be empty")
        # Create new memory
        memory = {
            "id": new_id,
            "project": project,
            "category": category,
            "content": content,
            "source": source
        }

        # Add memory
        memories.append(memory)

        # Save updated data
        save_memories(data)
        return memory

        



    
    def get_memory(self, memory_id):
        data = load_memories()
        memories = data["memories"]
        for memory in memories:
            if memory["id"] == memory_id:
                return memory

        return None

    def update_memory(self, memory_id, new_content):
        data = load_memories()
        memories = data["memories"]
        for memory in memories:

         if memory["id"] == memory_id:

            memory["content"] = new_content

            save_memories(data)

            print("Memory updated successfully!")

            return True

        print("Memory not found!")

        return False

    def delete_memory(self, memory_id):
        data = load_memories()
        memories = data["memories"]

        memory_to_delete = None

        for memory in memories:
           if memory["id"] == memory_id:
             memory_to_delete = memory
             break

        if memory_to_delete is not None:
            memories.remove(memory_to_delete)
            save_memories(data)
            print("Memory deleted successfully!")
            return True

        print("Memory not found!")
        return False

    def search_memory(self, keyword):
        data = load_memories()
        memories = data["memories"]
        results = []
        for memory in memories:
           if (keyword.lower() in memory["project"].lower()
            or keyword.lower() in memory["category"].lower()
            or keyword.lower() in memory["content"].lower()):

            results.append(memory)

        return results

    def get_project_memories(self, project):
         data = load_memories()
         memories = data["memories"]

         results = []

         for memory in memories:
            if memory["project"].lower() == project.lower():
               results.append(memory)

         return results