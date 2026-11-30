from git_tracker import (
    is_commit_processed,
    mark_commit_processed
)

repository = "test_repository"
commit_hash = "abc123test"

print("Before insertion:")
print(is_commit_processed(repository, commit_hash))

print("\nInserting commit:")
print(mark_commit_processed(repository, commit_hash))

print("\nAfter insertion:")
print(is_commit_processed(repository, commit_hash))

print("\nTrying duplicate insertion:")
print(mark_commit_processed(repository, commit_hash))