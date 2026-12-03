
from markdown_reader import (
    get_markdown_files,
    read_markdown_file
)

from markdown_chunker import chunk_markdown


repo_path = "."

files = get_markdown_files(repo_path)

for file_path in files:

    content = read_markdown_file(file_path)

    if not content:
        continue

    chunks = chunk_markdown(content)
    print("CHUNKS:", chunks)
    print("\nFile:", file_path)
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks):

        print(f"\n--- Chunk {index} ---")
        print(chunk)
