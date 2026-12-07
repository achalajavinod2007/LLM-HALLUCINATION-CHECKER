
import re


def extract_claims(text):
    """
    Extract individual claims from English,
    Malayalam and Tamil text.
    """

    if not isinstance(text, str) or not text.strip():
        return []

    # Split text into individual sentences
    sentences = re.split(r'(?<=[.!?।])\s+', text)

    # Remove empty sentences and extra spaces
    claims = [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]

    return claims
