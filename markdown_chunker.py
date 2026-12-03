
import re


def split_markdown_blocks(markdown_text):
    """
    Split Markdown into paragraph/code blocks while preserving
    the heading hierarchy.
    """

    lines = markdown_text.splitlines()

    heading_stack = []
    blocks = []

    current_lines = []
    inside_code_block = False

    for line in lines:

        # Detect Markdown code fences
        if re.match(r"^\s*(```|~~~)", line):

            current_lines.append(line)

            if not inside_code_block:
                inside_code_block = True
            else:
                inside_code_block = False

            continue

        # Headings outside code blocks
        heading_match = None

        if not inside_code_block:
            heading_match = re.match(
                r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$",
                line
            )

        if heading_match:

            # Save the paragraph before this heading
            if current_lines:
                text = "\n".join(current_lines).strip()

                if text:
                    context = " > ".join(heading_stack)
                    blocks.append((context, text))

                current_lines = []

            level = len(heading_match.group(1))
            heading = heading_match.group(2).strip()

            # Remove headings at the same or deeper level
            heading_stack = heading_stack[:level - 1]

            heading_stack.append(heading)

            continue

        # Blank line separates paragraphs outside code blocks
        if not line.strip() and not inside_code_block:

            if current_lines:
                text = "\n".join(current_lines).strip()

                if text:
                    context = " > ".join(heading_stack)
                    blocks.append((context, text))

                current_lines = []

        else:
            current_lines.append(line)

    # Save the final block
    if current_lines:
        text = "\n".join(current_lines).strip()

        if text:
            context = " > ".join(heading_stack)
            blocks.append((context, text))

    return blocks


def split_long_text(text, max_chars, overlap_chars):
    """
    Split a single oversized block into smaller pieces.
    Adjacent pieces share some overlapping text.
    """

    chunks = []
    start = 0

    while start < len(text):

        end = start + max_chars

        chunks.append(text[start:end])

        if end >= len(text):
            break

        start = end - overlap_chars

    return chunks


def chunk_markdown(
    markdown_text,
    max_chars=2000,
    overlap_chars=200
):
    """
    Convert a Markdown document into structure-aware chunks.
    """

    if max_chars <= 0:
        raise ValueError("max_chars must be greater than zero")

    if overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError(
            "overlap_chars must be non-negative and smaller than max_chars"
        )

    blocks = split_markdown_blocks(markdown_text)

    chunks = []

    current_context = None
    current_text = ""

    def save_chunk():
        if not current_text:
            return

        if current_context:
            heading_context = f"Section: {current_context}\n\n"
        else:
            heading_context = ""

        chunks.append(heading_context + current_text)

    for context, text in blocks:

        # Start a new chunk when the heading context changes
        if context != current_context:

            save_chunk()

            current_context = context
            current_text = ""

        # Handle a block that is larger than the chunk limit
        if len(text) > max_chars:

            save_chunk()
            current_text = ""

            pieces = split_long_text(
                text,
                max_chars,
                overlap_chars
            )

            # All but the final piece become independent chunks
            for piece in pieces[:-1]:

                if context:
                    prefix = f"Section: {context}\n\n"
                else:
                    prefix = ""

                chunks.append(prefix + piece)

            current_text = pieces[-1]

            continue

        # Add a paragraph if it fits in the current chunk
        if not current_text:

            current_text = text

        elif len(current_text) + len(text) + 2 <= max_chars:

            current_text += "\n\n" + text

        else:

            # Preserve some previous context in the next chunk
            previous_context = current_text[-overlap_chars:]

            save_chunk()

            current_text = (
                previous_context
                + "\n\n"
                + text
            )

    save_chunk()

    return chunks
