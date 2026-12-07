
from .language_detection import detect_language
from .text_processing import preprocess_text
from .claim_extraction import extract_claims
from .translation import translate_text


def multilingual_pipeline(text):

    # 1. Detect language
    language_result = detect_language(text)

    if not language_result["supported"]:
        return {"error": "Unsupported language"}

    language = language_result["language"]
    language_code = language_result["code"]

    # 2. Clean the text
    cleaned_text = preprocess_text(text)

    # 3. Extract claims
    claims = extract_claims(cleaned_text)

    # 4. Translate complete text into English
    translated_text = translate_text(
        cleaned_text,
        target_language="english",
        source_language=language_code
    )

    # 5. Translate each claim into English
    translated_claims = []

    for claim in claims:

        if isinstance(claim, dict):
            original_claim = claim["claim"]
        else:
            original_claim = claim

        english_claim = translate_text(
            original_claim,
            target_language="english",
            source_language=language_code
        )

        translated_claims.append({
            "original_claim": original_claim,
            "english_claim": english_claim
        })

    # 6. Return results
    return {
        "language": language,
        "cleaned_text": cleaned_text,
        "claims": claims,
        "translated_text": translated_text,
        "translated_claims": translated_claims
    }
