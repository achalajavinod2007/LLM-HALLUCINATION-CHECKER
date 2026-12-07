
from .translation import translate_text

samples = [
    {
        "language": "Malayalam",
        "code": "ml",
        "text": "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റുന്നു."
    },
    {
        "language": "Tamil",
        "code": "ta",
        "text": "செயற்கை நுண்ணறிவு உலகை மாற்றுகிறது."
    }
]

for sample in samples:

    print("\nLanguage:", sample["language"])
    print("Original:", sample["text"])

    try:
        result = translate_text(
            sample["text"],
            target_language="en",
            source_language=sample["code"]
        )

        print("English Translation:", result)

    except Exception as e:
        print("Error:", e)

    print("-------------------------")
