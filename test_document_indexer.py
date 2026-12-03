
from markdown_reader import get_markdown_files
from document_indexer import index_markdown_file

repo_path = "."
project_name = "Memorify"

files = get_markdown_files(repo_path)

total_chunks = 0

for file_path in files:

    count = index_markdown_file(
        file_path,
        repo_path,
        project_name
    )

    total_chunks += count

    print(file_path, "->", count, "chunks indexed")

print("\nTotal chunks indexed:", total_chunks)
