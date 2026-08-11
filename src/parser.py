from pathlib import Path

from pypdf import PdfReader


def clean_text(text: str) -> str:
    """Normalize extracted document text."""

    if not text:
        return ""

    lines = text.splitlines()

    cleaned_lines = [
        " ".join(line.split())
        for line in lines
        if line.strip()
    ]

    return "\n".join(cleaned_lines)


def extract_pdf_text(file_path: str) -> str:
    """Extract text from a PDF file."""

    reader = PdfReader(file_path)

    pages = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)

    return clean_text("\n".join(pages))


def extract_txt_text(file_path: str) -> str:
    """Extract text from a TXT file."""

    text = Path(file_path).read_text(
        encoding="utf-8"
    )

    return clean_text(text)


def extract_document(file_path: str) -> str:
    """Extract text based on the document type."""

    path = Path(file_path)

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    if extension == ".txt":
        return extract_txt_text(file_path)

    raise ValueError(
        f"Unsupported document type: {extension}"
    )