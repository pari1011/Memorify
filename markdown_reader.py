
from pathlib import Path


IGNORED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build"
}


def get_markdown_files(repo_path):

    repo_path = Path(repo_path)

    markdown_files = []

    for file_path in repo_path.rglob("*.md"):

        # Ignore unwanted directories
        if any(
            part in IGNORED_DIRECTORIES
            for part in file_path.parts
        ):
            continue

        markdown_files.append(file_path)

    return markdown_files


def read_markdown_file(file_path):

    file_path = Path(file_path)

    try:
        content = file_path.read_text(
            encoding="utf-8"
        )

        return content

    except UnicodeDecodeError:
        print("Skipping file with unsupported encoding:", file_path)
        return None

    except OSError as error:
        print("Could not read file:", file_path)
        print("Error:", error)
        return None
