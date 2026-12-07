
from .cross_language_comparison import compare_languages

texts = [
    "Artificial Intelligence is changing the world!",
    "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റുന്നു!",
    "இந்தியா ஒரு பெரிய நாடு."
]

print("CROSS-LANGUAGE CLAIM COMPARISON")

try:
    result = compare_languages(texts)

    print("\nIndividual Results:")

    for item in result["processed_results"]:
        print("\nLanguage:", item["language"])
        print("Original Claims:", item["claims"])
        print("English Translation:", item["translated_text"])

    print("\nSimilarity Comparisons:")

    for comparison in result["comparisons"]:
        print(comparison)

except Exception as e:
    print("Error:", e)
