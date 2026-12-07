
import re


def clean_text(text):
    """
    Clean English, Malayalam and Tamil text.
    """

    if not isinstance(text, str):
        return ""

    # Remove extra spaces and newlines
    text = re.sub(r'\s+', ' ', text)

    # Remove unnecessary symbols while preserving
    # English, Malayalam and Tamil characters
    text = re.sub(
        r'[^\w\s.,!?;:\u0D00-\u0D7F\u0B80-\u0BFF]',
        '',
        text,
        flags=re.UNICODE
    )

    return text.strip()


def preprocess_text(text):
    """
    Prepare text for further NLP processing.
    """

    cleaned = clean_text(text)

    return cleaned
