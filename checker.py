
import re
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Step 1: Extract text from uploaded PDF
def extract_pdf_text(uploaded_file):

    reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            pdf_text += page_text + "\n"

    return pdf_text


# Step 2: Verify one claim against PDF text
def verify_claim(claim, pdf_text, threshold=0.25):

    if not isinstance(claim, str) or not claim.strip():
        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0
        }

    if not isinstance(pdf_text, str) or not pdf_text.strip():
        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0
        }

    # Divide PDF text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', pdf_text)

    sentences = [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]

    if not sentences:
        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0
        }

    # Compare the claim with PDF sentences
    try:
        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform([claim] + sentences)

        scores = cosine_similarity(
            vectors[0:1],
            vectors[1:]
        )[0]

        best_score = float(max(scores))

    except ValueError:
        return {
            "claim": claim,
            "status": "Needs Review",
            "similarity": 0.0
        }

    # Decide the result
    if best_score >= threshold:
        status = "Supported"
    else:
        status = "Unsupported"

    return {
        "claim": claim,
        "status": status,
        "similarity": round(best_score, 3)
    }


# Step 3: Verify multiple claims
def verify_claims(claims, pdf_text):

    results = []

    for claim in claims:

        result = verify_claim(claim, pdf_text)

        results.append(result)

    return results
