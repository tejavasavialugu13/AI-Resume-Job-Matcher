
import pymupdf
from pathlib import Path


def extract_resume_text(file_path):
    """Extract readable text from a PDF resume."""

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError("Resume file was not found.")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    extracted_text = []

    try:
        with pymupdf.open(pdf_path) as document:
            if len(document) == 0:
                raise ValueError("The PDF contains no pages.")

            for page in document:
                page_text = page.get_text("text")

                if page_text.strip():
                    extracted_text.append(page_text)

    except pymupdf.FileDataError as error:
        raise ValueError("The PDF is invalid or damaged.") from error

    resume_text = "\n".join(extracted_text).strip()

    if not resume_text:
        raise ValueError(
            "No readable text found. Scanned PDF files need OCR support."
        )

    return resume_text


def get_resume_info(file_path):
    """Return extracted text and basic resume statistics."""

    text = extract_resume_text(file_path)

    return {
        "text": text,
        "word_count": len(text.split()),
        "character_count": len(text),
        "line_count": len(text.splitlines())
    }
