
import re

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. EXTRACT TEXT FROM PDF
# ==========================================

def extract_pdf_text(uploaded_file):

    reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            pdf_text += page_text + "\n"

    return pdf_text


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
# 3. VERIFY ONE CLAIM USING TF-IDF
# ==========================================

def verify_claim(claim, pdf_text, threshold=0.25):

    if not isinstance(claim, str) or not claim.strip():

        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0,
            "evidence": ""
        }

    if not isinstance(pdf_text, str) or not pdf_text.strip():

        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0,
            "evidence": ""
        }

    sentences = split_into_sentences(pdf_text)

    if not sentences:

        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0,
            "evidence": ""
        }

    try:

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(
            [claim] + sentences
        )

        scores = cosine_similarity(
            vectors[0:1],
            vectors[1:]
        )[0]

        best_index = scores.argmax()

        best_score = float(scores[best_index])

        best_evidence = sentences[best_index]

    except ValueError:

        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0,
            "evidence": ""
        }

    # TF-IDF measures similarity, not factual truth
    if best_score >= threshold:

        status = "High Similarity"

    else:

        status = "Low Similarity"

    return {
        "claim": claim,
        "status": status,
        "similarity": round(best_score, 3),
        "evidence": best_evidence
    }


# ==========================================
# 4. VERIFY MULTIPLE CLAIMS
# ==========================================

def verify_claims(claims, pdf_text):

    results = []

    for item in claims:

        if isinstance(item, dict):
            claim = item.get("claim", "")
        else:
            claim = item

        result = verify_claim(
            claim,
            pdf_text
        )

        results.append(result)

    return results
