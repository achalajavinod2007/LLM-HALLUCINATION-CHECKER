
import re
import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. LOAD NLI MODEL
# ==========================================

MODEL_NAME = "cross-encoder/nli-deberta-v3-base"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME
)

model.eval()


# ==========================================
# 2. SPLIT PDF INTO SENTENCES
# ==========================================

def split_into_sentences(text):

    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


# ==========================================
# 3. FIND RELEVANT EVIDENCE
# ==========================================

def find_relevant_sentences(claim, reference_text, top_k=5):

    sentences = split_into_sentences(reference_text)

    if not sentences:
        return []

    try:

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(
            [claim] + sentences
        )

        scores = cosine_similarity(
            vectors[0:1],
            vectors[1:]
        )[0]

        ranked_indices = scores.argsort()[::-1]

        return [
            sentences[i]
            for i in ranked_indices[:top_k]
            if scores[i] > 0
        ]

    except ValueError:

        return []


# ==========================================
# 4. CHECK CLAIM USING NLI
# ==========================================

def check_claim_nli(reference_text, claim):

    if not isinstance(reference_text, str) or not isinstance(claim, str):

        return {
            "status": "Needs Review",
            "scores": {},
            "evidence": []
        }

    if not reference_text.strip() or not claim.strip():

        return {
            "status": "Needs Review",
            "scores": {},
            "evidence": []
        }

    # Find relevant PDF sentences
    evidence = find_relevant_sentences(
        claim,
        reference_text
    )

    if not evidence:

        return {
            "status": "Uncertain",
            "scores": {},
            "evidence": []
        }

    all_scores = []

    # Compare each relevant sentence with the claim
    for sentence in evidence:

        inputs = tokenizer(
            sentence,
            claim,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        with torch.no_grad():

            outputs = model(**inputs)

            probabilities = torch.softmax(
                outputs.logits,
                dim=1
            )[0]

        # Read model labels
        labels = model.config.id2label

        scores = {
            labels[i].lower(): probabilities[i].item()
            for i in range(len(labels))
        }

        all_scores.append(scores)

    # ==========================================
    # 5. SELECT BEST RELEVANT NLI RESULT
    # ==========================================

    best_scores = max(
        all_scores,
        key=lambda scores: max(
            scores.get("entailment", 0),
            scores.get("contradiction", 0)
        )
    )

    entailment_score = best_scores.get("entailment", 0)
    contradiction_score = best_scores.get("contradiction", 0)

    if (
        entailment_score >= 0.5
        and entailment_score > contradiction_score
    ):

        status = "Supported"

    elif (
        contradiction_score >= 0.5
        and contradiction_score > entailment_score
    ):

        status = "Contradicted"

    else:

        status = "Uncertain"

    # Format confidence scores
    formatted_scores = {
        label: round(score, 4)
        for label, score in best_scores.items()
    }

    # Return final result
    return {
        "status": status,
        "scores": formatted_scores,
        "evidence": evidence
    }
