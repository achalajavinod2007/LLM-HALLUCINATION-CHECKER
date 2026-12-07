
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from .language_detection import detect_language

MODEL_NAME = "facebook/nllb-200-distilled-600M"

# Load the model only once
tokenizer = None
model = None

LANGUAGE_CODES = {
    "en": "eng_Latn",
    "ml": "mal_Mlym",
    "ta": "tam_Taml",
    "english": "eng_Latn",
    "malayalam": "mal_Mlym",
    "tamil": "tam_Taml"
}


def load_translation_model():
    global tokenizer, model

    if tokenizer is None or model is None:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

    return tokenizer, model


def translate_text(text, target_language="en", source_language="auto"):

    if not isinstance(text, str) or not text.strip():
        return ""

    if source_language == "auto":
        result = detect_language(text)

        if not result["supported"]:
            raise ValueError("Unsupported source language")

        source_language = result["code"]

    source_code = LANGUAGE_CODES.get(source_language.lower())
    target_code = LANGUAGE_CODES.get(target_language.lower())

    if source_code is None or target_code is None:
        raise ValueError("Unsupported language")

    if source_code == target_code:
        return text

    try:
        tokenizer, model = load_translation_model()

        tokenizer.src_lang = source_code

        inputs = tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        with torch.no_grad():
            translated_tokens = model.generate(
                **inputs,
                forced_bos_token_id=tokenizer.convert_tokens_to_ids(
                    target_code
                ),
                max_length=512
            )

        translated_text = tokenizer.batch_decode(
            translated_tokens,
            skip_special_tokens=True
        )[0]

        return translated_text

    except Exception as e:
        raise RuntimeError(f"Translation failed: {e}") from e
