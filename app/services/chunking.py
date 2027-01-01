
import re


# --------------------------------------------------
# 1. Normalize PDF Text
# --------------------------------------------------

def normalize_pdf_text(text: str) -> str:
    """Normalize extracted PDF text while preserving paragraphs."""

    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Normalize spaces on individual lines.
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]

    return "\n".join(lines).strip()


# --------------------------------------------------
# 2. Detect Section Headings
# --------------------------------------------------

def is_section_heading(line: str) -> bool:
    """Identify numbered section headings, not numbered list items."""

    match = re.match(r"^(\d+)\.\s+(.+)$", line.strip())

    if not match:
        return False

    title = match.group(2).strip()

    # Known heading patterns in addition to general title heuristics.
    heading_starts = (
        "What ",
        "Why ",
        "How ",
        "Example ",
        "Important ",
        "Quick ",
        "The main ",
    )

    return (
        title.startswith(heading_starts)
        or (
            not title.endswith(".")
            and len(title.split()) <= 12
        )
    )


# --------------------------------------------------
# 3. Split Document into Sections
# --------------------------------------------------

def split_into_sections(text: str) -> list[dict]:
    """Group document content under its section headings."""

    text = normalize_pdf_text(text)
    lines = text.split("\n")

    sections = []
    current_heading = ""
    current_content = []

    def save_section():
        content = " ".join(current_content).strip()

        if current_heading or content:
            sections.append({
                "heading": current_heading,
                "content": content
            })

        current_content.clear()

    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if not line:
            i += 1
            continue

        # Handle a heading number extracted onto its own line.
        if re.fullmatch(r"\d+\.", line) and i + 1 < len(lines):
            next_line = lines[i + 1].strip()

            if next_line:
                combined = f"{line} {next_line}"

                if is_section_heading(combined):
                    save_section()
                    current_heading = combined
                    i += 2
                    continue

        if is_section_heading(line):
            save_section()
            current_heading = line
            i += 1
            continue

        current_content.append(line)
        i += 1

    save_section()

    return sections


# --------------------------------------------------
# 4. Split Text into Sentences
# --------------------------------------------------

def split_into_sentences(text: str) -> list[str]:
    """Split text into sentences with basic abbreviation protection."""

    abbreviations = [
        "e.g.",
        "i.e.",
        "Dr.",
        "Mr.",
        "Mrs.",
        "Fig."
    ]

    for abbreviation in abbreviations:
        text = text.replace(
            abbreviation,
            abbreviation.replace(".", "<DOT>")
        )

    parts = re.split(
        r'(?<=[.!?])\s+(?=[A-Z0-9"\'(])',
        text
    )

    return [
        part.replace("<DOT>", ".").strip()
        for part in parts
        if part.strip()
    ]


# --------------------------------------------------
# 5. Split Oversized Text
# --------------------------------------------------

def split_long_text(text: str, chunk_size: int) -> list[str]:
    """Split oversized text at sentence and word boundaries."""

    sentences = split_into_sentences(text)

    pieces = []
    current = ""

    for sentence in sentences:

        if len(sentence) > chunk_size:

            if current:
                pieces.append(current)
                current = ""

            words = sentence.split()
            word_chunk = ""

            for word in words:
                candidate = f"{word_chunk} {word}".strip()

                if len(candidate) <= chunk_size:
                    word_chunk = candidate
                else:
                    if word_chunk:
                        pieces.append(word_chunk)

                    # Handle an unusually long individual word.
                    if len(word) > chunk_size:
                        for start in range(0, len(word), chunk_size):
                            pieces.append(word[start:start + chunk_size])
                        word_chunk = ""
                    else:
                        word_chunk = word

            if word_chunk:
                pieces.append(word_chunk)

            continue

        candidate = f"{current} {sentence}".strip()

        if len(candidate) <= chunk_size:
            current = candidate
        else:
            if current:
                pieces.append(current)

            current = sentence

    if current:
        pieces.append(current)

    return pieces


# --------------------------------------------------
# 6. Create Chunks
# --------------------------------------------------

def create_chunks(
    documents: list[dict],
    chunk_size: int = 500,
    overlap_sentences: int = 1
) -> list[dict]:
    """Create section-aware hybrid chunks."""

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap_sentences < 0:
        raise ValueError("Overlap sentences cannot be negative.")

    chunks = []
    chunk_index = 0

    for document in documents:

        sections = split_into_sections(document["text"])

        for section in sections:

            heading = section["heading"]
            content = section["content"]

            # Keep heading with the section's content.
            section_text = " ".join(
                part for part in [heading, content] if part
            )

            if not section_text:
                continue

            # Split section if it exceeds the chunk limit.
            if len(section_text) <= chunk_size:
                units = [section_text]
            else:
                units = split_long_text(
                    section_text,
                    chunk_size
                )

            current = []

            for unit in units:

                candidate = " ".join(current + [unit])

                if current and len(candidate) > chunk_size:

                    chunk_text = " ".join(current)

                    chunks.append({
                        "text": chunk_text,
                        "metadata": {
                            **document["metadata"],
                            "chunk_index": chunk_index,
                            "section_heading": section["heading"]
                        }
                    })

                    chunk_index += 1

                    # Apply overlap only within this section.
                    previous_sentences = split_into_sentences(
                        current[-1]
                    )

                    overlap = (
                        previous_sentences[-overlap_sentences:]
                        if overlap_sentences > 0
                        else []
                    )

                    overlap_text = " ".join(overlap)

                    if (
                        overlap_text
                        and len(overlap_text + " " + unit) <= chunk_size
                    ):
                        current = [overlap_text, unit]
                    else:
                        current = [unit]

                else:
                    current.append(unit)

            if current:
                chunks.append({
                    "text": " ".join(current),
                    "metadata": {
                        **document["metadata"],
                        "chunk_index": chunk_index
                    }
                })

                chunk_index += 1

    return chunks


# --------------------------------------------------
# 7. Validate Chunks
# --------------------------------------------------

def validate_chunks(
    chunks: list[dict],
    chunk_size: int = 500
) -> None:
    """Validate chunk size, content, metadata and IDs."""

    seen_ids = set()

    for chunk in chunks:

        text = chunk.get("text", "")
        metadata = chunk.get("metadata", {})

        if not text.strip():
            raise ValueError("Empty chunk detected.")

        if len(text) > chunk_size:
            raise ValueError(
                f"Chunk exceeds {chunk_size} characters: "
                f"{len(text)} characters."
            )

        if not metadata.get("source"):
            raise ValueError("Missing source metadata.")

        if "page" not in metadata:
            raise ValueError("Missing page metadata.")

        if "chunk_index" not in metadata:
            raise ValueError("Missing chunk index.")

        chunk_id = metadata["chunk_index"]

        if chunk_id in seen_ids:
            raise ValueError(
                f"Duplicate chunk index detected: {chunk_id}"
            )

        seen_ids.add(chunk_id)
