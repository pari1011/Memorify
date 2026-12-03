
from markdown_chunker import chunk_markdown


sample_document = """
# Load Balancing

PulseMesh distributes incoming requests across multiple backend servers.

## Round Robin

Requests are distributed sequentially across available servers.

## Least Connections

Requests are sent to the server with the fewest active connections.

## Weighted Round Robin

Servers receive requests according to their assigned weights.

### Weight Configuration

Each backend server can have a different weight.
"""


chunks = chunk_markdown(sample_document)

for index, chunk in enumerate(chunks):

    print(f"\n{'=' * 50}")
    print(f"CHUNK {index}")
    print('=' * 50)

    print(chunk)
