
from markdown_reader import (
    get_markdown_files,
    read_markdown_file
)

repo_path = "."

files = get_markdown_files(repo_path)

print("Markdown files found:", len(files))

for file_path in files:

    print("\nFile:", file_path)

    content = read_markdown_file(file_path)
    print("RAW FILE CONTENT:")
    print(repr(content))
    if content:
        print("Characters:", len(content))
        print("Preview:", content[:200])
