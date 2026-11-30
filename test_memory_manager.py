from memory_manager import decide_memory, validate_decision

existing_memories = [
    {
        "id": 101,
        "project": "CampusCart",
        "category": "Technology",
        "content": "CampusCart uses React for its frontend."
    },
    {
        "id": 102,
        "project": "CampusCart",
        "category": "Database",
        "content": "CampusCart uses MySQL to store product and order data."
    }
]

new_memory = {
    "project": "CampusCart",
    "category": "Database",
    "content": "CampusCart now uses PostgreSQL instead of MySQL to store product and order data."
}

decision = decide_memory(new_memory, existing_memories)

print("LLM Decision:", decision)
print("Is Decision Valid:", validate_decision(decision, existing_memories))