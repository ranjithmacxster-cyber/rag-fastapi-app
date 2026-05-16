import re
import unicodedata

def clean_text(text: str) -> str:
    # Normalize unicode
    text = unicodedata.normalize("NFKC", text)

    # Fix PDF hyphenation
    text = re.sub(r"-\n", "", text)

    # Replace newlines with space
    text = re.sub(r"\n+", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()