
from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF document page by page.
    """

    path = Path(file_path)

    # Validate file existence
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    # Validate file extension
    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    # Read PDF
    try:
        reader = PdfReader(str(path))

        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported.")

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if not text.strip():
                continue

            documents.append({
                "text": text.strip(),
                "metadata": {
                    "source": path.name,
                    "page": page_number
                }
            })

        if not documents:
            raise ValueError("No readable text found in this PDF.")

        return documents

    except ValueError:
        raise

    except Exception as error:
        raise RuntimeError(
            f"Failed to process PDF: {error}"
        ) from error
