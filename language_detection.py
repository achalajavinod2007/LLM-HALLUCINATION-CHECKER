
from langdetect import detect, detect_langs, LangDetectException
from langdetect import DetectorFactory

# Make language detection consistent
DetectorFactory.seed = 0

# Languages supported by our project
SUPPORTED_LANGUAGES = {
    "en": "English",
    "ml": "Malayalam",
    "ta": "Tamil"
}


def detect_language(text):

    # Check for empty input
    if not text or not text.strip():
        return {
            "language": "Unknown",
            "code": None,
            "confidence": 0.0,
            "supported": False
        }

    try:
        # Identify the language
        detected_code = detect(text)

        # Calculate detection confidence
        probabilities = detect_langs(text)
        confidence = probabilities[0].prob

        # Get language name
        language_name = SUPPORTED_LANGUAGES.get(
            detected_code, "Other language"
        )

        return {
            "language": language_name,
            "code": detected_code,
            "confidence": round(confidence, 3),
            "supported": detected_code in SUPPORTED_LANGUAGES
        }

    except LangDetectException:
        return {
            "language": "Unknown",
            "code": None,
            "confidence": 0.0,
            "supported": False
        }
