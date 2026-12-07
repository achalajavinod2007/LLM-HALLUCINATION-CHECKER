
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from .pipeline import multilingual_pipeline

# Load semantic similarity model
MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

_model = None


def load_similarity_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def compare_languages(texts, threshold=0.7):

    if len(texts) < 2:
        raise ValueError("Please provide at least two texts to compare.")

    results = []

    # Process each text
    for text in texts:

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Input texts cannot be empty.")

        result = multilingual_pipeline(text)

        if "error" in result:
            raise ValueError(result["error"])

        results.append(result)

    # Get English translations
    translated_texts = [
        result["translated_text"]
        for result in results
    ]

    # Generate semantic embeddings
    model = load_similarity_model()

    embeddings = model.encode(translated_texts)

    # Calculate semantic similarity
    similarity_matrix = cosine_similarity(embeddings)

    comparisons = []

    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):

            score = float(similarity_matrix[i][j])

            comparisons.append({
                "language_1": results[i]["language"],
                "language_2": results[j]["language"],
                "similarity": round(score, 3),
                "same_meaning": score >= threshold
            })

    return {
        "processed_results": results,
        "comparisons": comparisons
    }
