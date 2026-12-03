
from database import execute_query
from embeddings import generate_embedding
from pgvector import Vector


def search_documents(query_text, project=None):

    query_embedding = Vector(
        generate_embedding(query_text)
    )

    if project:

        query = """
        SELECT
            id,
            project,
            file_path,
            chunk_index,
            content,
            1 - (embedding <=> %s) AS similarity
        FROM document_chunks
        WHERE project = %s
        ORDER BY embedding <=> %s
        LIMIT 5;
        """

        params = (
            query_embedding,
            project,
            query_embedding
        )

    else:

        query = """
        SELECT
            id,
            project,
            file_path,
            chunk_index,
            content,
            1 - (embedding <=> %s) AS similarity
        FROM document_chunks
        ORDER BY embedding <=> %s
        LIMIT 5;
        """

        params = (
            query_embedding,
            query_embedding
        )

    return execute_query(query, params)
