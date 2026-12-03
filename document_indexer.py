
import hashlib
from pathlib import Path

from markdown_reader import read_markdown_file
from markdown_chunker import chunk_markdown
from embeddings import generate_embedding
from database import execute_query
from pgvector import Vector


def is_chunk_unchanged(
    repository,
    file_path,
    chunk_index,
    content_hash
):

    query = """
    SELECT id
    FROM document_chunks
    WHERE repository = %s
      AND file_path = %s
      AND chunk_index = %s
      AND content_hash = %s;
    """

    result = execute_query(
        query,
        (
            repository,
            file_path,
            chunk_index,
            content_hash
        ),
        fetchone=True
    )

    return result is not None


def index_markdown_file(file_path, repo_path, project_name):

    file_path = Path(file_path)
    repo_path = Path(repo_path).resolve()

    content = read_markdown_file(file_path)

    if not content:
        return 0

    chunks = chunk_markdown(content)

    relative_path = str(
        file_path.resolve().relative_to(repo_path)
    )

    repository = str(repo_path)

    indexed_count = 0
    skipped_count = 0

    for index, chunk in enumerate(chunks):

        # Generate a fingerprint of the chunk
        content_hash = hashlib.sha256(
            chunk.encode("utf-8")
        ).hexdigest()

        # Check whether the chunk is unchanged
        if is_chunk_unchanged(
            repository,
            relative_path,
            index,
            content_hash
        ):
            skipped_count += 1
            continue

        # Generate embedding only for new or modified chunks
        embedding = Vector(
            generate_embedding(chunk)
        )

        query = """
        INSERT INTO document_chunks (
            repository,
            project,
            file_path,
            chunk_index,
            content,
            content_hash,
            embedding
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)

        ON CONFLICT (repository, file_path, chunk_index)
        DO UPDATE SET
            content = EXCLUDED.content,
            content_hash = EXCLUDED.content_hash,
            embedding = EXCLUDED.embedding,
            indexed_at = CURRENT_TIMESTAMP

        RETURNING id;
        """

        execute_query(
            query,
            (
                repository,
                project_name,
                relative_path,
                index,
                chunk,
                content_hash,
                embedding
            ),
            fetchone=True
        )

        indexed_count += 1
        # Delete chunks that no longer exist in the file
    query = """
    DELETE FROM document_chunks
    WHERE repository = %s
      AND file_path = %s
      AND chunk_index >= %s;
    """

    execute_query(
        query,
        (repository, relative_path, len(chunks)),
        fetchall=False
    )
    print("File:", relative_path)
    print("New or updated chunks:", indexed_count)
    print("Unchanged chunks skipped:", skipped_count)

    return indexed_count
