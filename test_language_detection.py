
from multilingual.language_detection import detect_language

# English test
english = "Artificial intelligence is changing the world."

# Malayalam test
malayalam = "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റിക്കൊണ്ടിരിക്കുന്നു."

# Tamil test
tamil = "செயற்கை நுண்ணறிவு உலகத்தை மாற்றி வருகிறது."

# Test all three languages
for text in [english, malayalam, tamil]:

    result = detect_language(text)

    print("\nInput:", text)
    print("Detected Language:", result["language"])
    print("Language Code:", result["code"])
    print("Confidence:", result["confidence"])
    print("Supported:", result["supported"])
