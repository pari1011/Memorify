
from database import execute_query


def is_commit_processed(repository, commit_hash):

    query = """
    SELECT id
    FROM git_syncs
    WHERE repository = %s
      AND commit_hash = %s;
    """

    result = execute_query(
        query,
        (repository, commit_hash),
        fetchone=True
    )

    return result is not None


def mark_commit_processed(repository, commit_hash):

    query = """
    INSERT INTO git_syncs (repository, commit_hash)
    VALUES (%s, %s)
    ON CONFLICT (repository, commit_hash) DO NOTHING
    RETURNING id;
    """

    result = execute_query(
        query,
        (repository, commit_hash),
        fetchone=True
    )

    return result is not None
