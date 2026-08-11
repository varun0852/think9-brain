from pathlib import Path
import re


def infer_document_type(filename: str) -> str:
    """Infer document type from the filename."""

    name = Path(filename).stem.lower()

    if "decision" in name:
        return "decision"

    if "sop" in name:
        return "sop"

    if "history" in name:
        return "brand_history"

    if "meeting" in name:
        return "meeting"

    if "policy" in name:
        return "policy"

    return "document"


def infer_brand(filename: str, text: str = "") -> str:
    """
    Infer the brand from document content when possible.

    Content-based inference is preferred because uploaded filenames
    may not contain the brand name. Filename inference is used as
    a fallback.
    """

    # --------------------------------------------------
    # 1. Try to identify the brand from document content
    # --------------------------------------------------

    if text:

        # Matches patterns such as:
        # "Brand: Brand A"
        # "Brand - Brand A"
        # "Brand: Brand B"
        brand_match = re.search(
            r"\bBrand\s*[:\-]\s*(Brand\s+[A-Z])\b",
            text,
            re.IGNORECASE,
        )

        if brand_match:
            return brand_match.group(1).title()

        # Matches phrases such as:
        # "Think9 Brand A History"
        # "Brand A entered its initial validation phase"
        brand_match = re.search(
            r"\bBrand\s+([A-Z])\b",
            text,
            re.IGNORECASE,
        )

        if brand_match:
            return f"Brand {brand_match.group(1).upper()}"

    # --------------------------------------------------
    # 2. Fall back to the filename
    # --------------------------------------------------

    name = Path(filename).stem.lower()

    if "brand_a" in name or "brand-a" in name:
        return "Brand A"

    if "brand_b" in name or "brand-b" in name:
        return "Brand B"

    if "brand_c" in name or "brand-c" in name:
        return "Brand C"

    # --------------------------------------------------
    # 3. Global document
    # --------------------------------------------------

    return "All Brands"