
import streamlit as st

from multilingual.pipeline import multilingual_pipeline
from multilingual.cross_language_comparison import compare_languages

from checker import extract_pdf_text, verify_claims
from nli_checker import check_claim_nli


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LLM Hallucination Checker",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 LLM Hallucination Checker")

st.subheader(
    "Multilingual AI-Based Answer Verification System"
)

st.write(
    "Upload a reference PDF and enter an AI-generated answer "
    "to check whether its claims are supported by the document."
)


# ==========================================
# 2. PDF UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "Upload Reference PDF",
    type=["pdf"]
)


# ==========================================
# 3. AI ANSWER INPUT
# ==========================================

answer = st.text_area(
    "Enter AI-Generated Answer",
    height=200
)


# ==========================================
# 4. CHECK ANSWER
# ==========================================

if st.button("Check Answer"):

    if uploaded_file is None:

        st.warning("Please upload a PDF document.")

    elif not answer.strip():

        st.warning("Please enter an AI-generated answer.")

    else:

        try:

            # Extract PDF text
            pdf_text = extract_pdf_text(uploaded_file)

            if not pdf_text.strip():

                st.error("No readable text found in the PDF.")

            else:

                st.success("PDF text extracted successfully!")

                # ==========================================
                # 5. MULTILINGUAL PROCESSING
                # ==========================================

                st.header("1. Multilingual Processing")

                result = multilingual_pipeline(answer)

                if result.get("error"):

                    st.error(result["error"])

                else:

                    st.write(
                        "**Detected Language:**",
                        result["language"]
                    )

                    st.write("**Cleaned Text:**")
                    st.write(result["cleaned_text"])

                    st.write("**Extracted Claims:**")

                    for item in result["claims"]:

                        if isinstance(item, dict):
                            st.write("•", item["claim"])
                        else:
                            st.write("•", item)

                    st.write("**Complete English Translation:**")
                    st.write(result["translated_text"])

                    # ==========================================
                    # 6. TF-IDF SIMILARITY VERIFICATION
                    # ==========================================

                    st.header(
                        "2. TF-IDF Similarity Verification"
                    )

                    st.info(
                        "TF-IDF measures textual similarity. "
                        "It does not independently prove factual accuracy."
                    )

                    # Use English-translated claims
                    english_claims = [
                        item["english_claim"]
                        for item in result["translated_claims"]
                    ]

                    verification_results = verify_claims(
                        english_claims,
                        pdf_text
                    )

                    for index, verification in enumerate(
                        verification_results
                    ):

                        st.subheader(f"Claim {index + 1}")

                        st.write(
                            "**English Claim:**",
                            verification["claim"]
                        )

                        st.write(
                            "**Similarity Status:**",
                            verification["status"]
                        )

                        st.write(
                            "**Similarity Score:**",
                            verification["similarity"]
                        )

                        st.write("**Most Relevant PDF Evidence:**")

                        if verification["evidence"]:

                            st.write(
                                verification["evidence"]
                            )

                        else:

                            st.info(
                                "No relevant evidence sentence found."
                            )

                        st.divider()

                    # ==========================================
                    # 7. NLI VERIFICATION
                    # ==========================================

                    st.header(
                        "3. Natural Language Inference (NLI)"
                    )

                    st.write(
                        "The English-translated claims are checked "
                        "against the reference PDF."
                    )

                    for index, item in enumerate(
                        result["translated_claims"]
                    ):

                        original_claim = item["original_claim"]
                        english_claim = item["english_claim"]

                        st.subheader(f"Claim {index + 1}")

                        st.write("**Original Claim:**")
                        st.write(original_claim)

                        st.write("**English Translation:**")
                        st.write(english_claim)

                        nli_result = check_claim_nli(
                            pdf_text,
                            english_claim
                        )

                        st.write("**NLI Verification:**")

                        if nli_result["status"] == "Supported":

                            st.success("Supported")

                        elif nli_result["status"] == "Contradicted":

                            st.error("Contradicted")

                        else:

                            st.warning(nli_result["status"])

                        st.write("**NLI Confidence Scores:**")

                        st.json(nli_result["scores"])

                        st.write("**Relevant PDF Evidence:**")

                        if nli_result["evidence"]:

                            for evidence_sentence in (
                                nli_result["evidence"]
                            ):

                                st.write("•", evidence_sentence)

                        else:

                            st.info(
                                "No relevant evidence sentences found."
                            )

                        st.divider()

        except Exception as e:

            st.error(f"An error occurred: {e}")


# ==========================================
# 8. CROSS-LANGUAGE COMPARISON
# ==========================================

st.divider()

st.header("4. Cross-Language Claim Comparison")

st.write(
    "Compare two claims written in different languages "
    "to identify whether they have similar meanings."
)

with st.form("cross_language_form"):

    claim_1 = st.text_area("Enter First Claim")

    claim_2 = st.text_area("Enter Second Claim")

    compare_button = st.form_submit_button("Compare Claims")

    if compare_button:

        if not claim_1.strip() or not claim_2.strip():

            st.warning("Please enter both claims.")

        else:

            try:

                comparison = compare_languages(
                    [claim_1, claim_2]
                )

                st.subheader("Comparison Results")

                st.write(comparison)

            except Exception as e:

                st.error(f"Comparison error: {e}")


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "LLM Hallucination Checker | "
    "Multilingual AI-Based Answer Verification System"
)
