
import streamlit as st

from multilingual.pipeline import multilingual_pipeline
from multilingual.cross_language_comparison import compare_languages

from checker import extract_pdf_text, verify_claims


# PAGE CONFIGURATION
st.set_page_config(
    page_title="LLM Hallucination Checker",
    page_icon="🔍",
    layout="wide"
)


# APPLICATION TITLE
st.title("🔍 LLM Hallucination Checker")

st.write(
    "Verify AI-generated answers using PDF documents "
    "and multilingual processing."
)


# ==========================================
# SECTION 1: PDF UPLOAD
# ==========================================

st.header("1. Upload Reference PDF")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"],
    key="pdf_upload"
)


# ==========================================
# SECTION 2: AI ANSWER VERIFICATION
# ==========================================

st.header("2. Enter AI-Generated Answer")

answer = st.text_area(
    "Enter your AI-generated answer",
    height=180,
    placeholder="Enter an answer in English, Malayalam, or Tamil...",
    key="ai_answer"
)


if st.button("Check Answer", key="check_answer"):

    if uploaded_file is None:

        st.warning("Please upload a PDF document.")

    elif not answer.strip():

        st.warning("Please enter an AI-generated answer.")

    else:

        try:

            with st.spinner("Reading PDF document..."):

                pdf_text = extract_pdf_text(uploaded_file)

            if not pdf_text.strip():

                st.error(
                    "No readable text found in the PDF."
                )

            else:

                st.success("PDF text extracted successfully!")

                with st.spinner("Processing your answer..."):

                    result = multilingual_pipeline(answer)

                if "error" in result:

                    st.error(result["error"])

                else:

                    st.subheader("Multilingual Processing Results")

                    st.write(
                        "Detected Language:",
                        result["language"]
                    )

                    st.write("Cleaned Text:")
                    st.write(result["cleaned_text"])

                    st.write("Extracted Claims:")

                    for i, claim in enumerate(
                        result["claims"], start=1
                    ):

                        st.write(f"{i}. {claim}")

                    st.write("English Translation:")
                    st.write(result["translated_text"])

                    # PDF VERIFICATION

                    st.subheader("PDF Verification Results")

                    verification_results = verify_claims(
                        result["claims"],
                        pdf_text
                    )

                    if not verification_results:

                        st.info("No claims were extracted.")

                    for item in verification_results:

                        st.write("Claim:", item["claim"])

                        st.write(
                            "Similarity Score:",
                            item["similarity"]
                        )

                        if item["status"] == "Supported":

                            st.success("Supported")

                        elif item["status"] == "Unsupported":

                            st.warning("Unsupported")

                        else:

                            st.info("Needs Review")

                        st.divider()

        except Exception as e:

            st.error(f"Verification Error: {e}")


# ==========================================
# SECTION 3: CROSS-LANGUAGE COMPARISON
# ==========================================

st.divider()

st.header("3. Cross-Language Claim Comparison")

st.write(
    "Compare claims written in English, Malayalam, or Tamil."
)


# Use a form to submit both claims together

with st.form("cross_language_form"):

    claim_1 = st.text_area(
        "Enter First Claim",
        placeholder="Enter the first claim...",
        key="first_claim"
    )

    claim_2 = st.text_area(
        "Enter Second Claim",
        placeholder="Enter the second claim...",
        key="second_claim"
    )

    compare_button = st.form_submit_button(
        "Compare Claims"
    )


# PROCESS COMPARISON

if compare_button:

    if not claim_1.strip() or not claim_2.strip():

        st.warning("Please enter both claims.")

    else:

        try:

            with st.spinner(
                "Detecting languages, translating and comparing claims..."
            ):

                comparison = compare_languages(
                    [claim_1, claim_2]
                )

            st.subheader("Comparison Results")

            for i, item in enumerate(
                comparison["processed_results"], start=1
            ):

                st.write(f"Claim {i}")

                st.write(
                    "Detected Language:",
                    item["language"]
                )

                st.write(
                    "English Translation:",
                    item["translated_text"]
                )

                st.divider()

            for item in comparison["comparisons"]:

                score = item["similarity"]

                st.write(
                    "Similarity Score:",
                    score
                )

                st.progress(
                    max(0.0, min(1.0, float(score)))
                )

                if item["same_meaning"]:

                    st.success(
                        "Both claims have similar meanings."
                    )

                else:

                    st.warning(
                        "The claims may have different meanings."
                    )

        except Exception as e:

            st.error(
                f"Cross-Language Comparison Error: {e}"
            )
