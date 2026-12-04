import re


def normalize_review_text(text: str) -> str:
    """
    Apply the same conservative text normalization used during
    the original Phase 3?5 modeling workflow.
    """
    if not isinstance(text, str):
        raise TypeError("Review text must be a string.")

    text = text.lower()
    text = text.replace("?", "'").replace("?", "'")
    text = re.sub(r"\\s+", " ", text)

    return text.strip()
