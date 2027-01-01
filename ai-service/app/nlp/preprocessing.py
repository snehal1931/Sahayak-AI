import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Basic multilingual text cleaning.
    Preserves Devanagari characters and English text.
    """

    # Normalize Unicode
    text = unicodedata.normalize("NFKC", text)

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove punctuation and special symbols.
    # Preserve English letters, digits and Devanagari.
    text = re.sub(
        r"[^\w\s\u0900-\u097F]",
        " ",
        text
    )

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
