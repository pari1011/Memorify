import git
from git_reader import get_recent_commits
import re
import os
from git_tracker import (
    is_commit_processed,
    mark_commit_processed
)
from memory_extractor import extract_memories
from memory_manager import process_memory
IGNORED_FILES = {
    ".env",
    ".env.local",
    ".env.production",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml"
}

IGNORED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build"
}

def contains_sensitive_content(diff):

    patterns = [
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----\r?\n[A-Za-z0-9+/=\r\n]{100,}",
        r"(?i)(api_key|secret_key|password|access_token)"
        r"\s*[:=]\s*['\"][^'\"]+['\"]",
        r"(?i)AIza[0-9A-Za-z_-]{30,}",
        r"(?i)gh[pousr]_[A-Za-z0-9]{20,}",
        r"(?i)sk-[A-Za-z0-9]{20,}"
    ]

    for pattern in patterns:

        if re.search(pattern, diff):
            
            return True

    return False
def is_relevant_file(filename):

    parts = filename.replace("\\", "/").split("/")

    # Ignore unwanted directories
    if any(part in IGNORED_DIRECTORIES for part in parts):
        return False

    # Ignore unwanted files
    if parts[-1] in IGNORED_FILES:
        return False

    # Ignore Python cache files
    if parts[-1].endswith(".pyc"):
        return False

    return True


def filter_commit_files(commit):

    relevant_files = []

    for file_data in commit["files"]:

        filename = file_data["filename"]

        if is_relevant_file(filename):
            relevant_files.append(file_data)

    return relevant_files




def prepare_commit_context(commit):

    relevant_files = filter_commit_files(commit)
    
    # No useful files found
    if not relevant_files:
        return None

    file_contexts = []

    for file_data in relevant_files:

       diff = file_data["diff"]

# Ignore empty diffs
       if not diff.strip():
          continue
       

# Skip the entire commit if sensitive content is detected
       if contains_sensitive_content(diff):
          return None

       file_contexts.append({
            "filename": file_data["filename"],
            "diff": diff[:4000]
        })

    if not file_contexts:
        return None

    commit_context = {
        "commit_id": commit["commit_id"],
        "message": commit["message"],
        "author": commit["author"],
        "date": commit["date"],
        "files": file_contexts
    }

    return commit_context

def process_git_commit(commit_context, project_name):

    # Convert structured commit data into readable text
    commit_text = f"""
    Project: {project_name}
    Git Commit Information:

    Commit ID: {commit_context["commit_id"]}
    Commit Message: {commit_context["message"]}
    Author: {commit_context["author"]}
    Date: {commit_context["date"]}

    Code Changes:
    """

    for file_data in commit_context["files"]:

        commit_text += f"""
        File: {file_data["filename"]}

        Changes:
        {file_data["diff"]}
        """

    # Extract memories using Gemini
    result = extract_memories(commit_text)

    saved_memories = []

    # Process every extracted memory
    for memory in result.memories:

        response = process_memory(
            memory,
            source="git_commit"
        )

        saved_memories.append(response)

    return saved_memories


def sync_git_repository():

    # Identify the current Git repository
    repo = git.Repo(
        ".",
        search_parent_directories=True
    )

    repository = repo.working_dir
    project_name = os.path.basename(repository)

    # Fetch all commits, oldest first
    commits = get_recent_commits(repo_path=repository)

    for commit in commits:

        commit_hash = commit["commit_id"]

        # Check whether this commit was already processed
        if is_commit_processed(repository, commit_hash):

            print("Skipping already processed commit:", commit_hash)
            continue

        # Prepare commit information for the LLM
        context = prepare_commit_context(commit)

        if context is None:
            print("Skipping irrelevant or sensitive commit:", commit_hash)
            continue

        print("\nProcessing commit:", context["message"])

        try:
            # Extract and save memories
            results = process_git_commit(
                context,
                project_name
            )

            # Mark commit as processed only after successful processing
            mark_commit_processed(repository, commit_hash)

            print("Results:", results)

        except Exception as e:
            print("Failed to process commit:", commit_hash)
            print("Error:", e)
            continue


if __name__ == "__main__":
    sync_git_repository()