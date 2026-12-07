
from .language_detection import detect_language
from .text_processing import preprocess_text
from .claim_extraction import extract_claims
from .translation import translate_text


def multilingual_pipeline(text):

    # 1. Detect language
    language_result = detect_language(text)

    if not language_result["supported"]:
        return {"error": "Unsupported language"}

    # 2. Clean the text
    cleaned_text = preprocess_text(text)

    # 3. Extract claims
    claims = extract_claims(cleaned_text)

    # 4. Translate into English
    translated_text = translate_text(cleaned_text, "english")

    return {
        "language": language_result["language"],
        "cleaned_text": cleaned_text,
        "claims": claims,
        "translated_text": translated_text
    }
