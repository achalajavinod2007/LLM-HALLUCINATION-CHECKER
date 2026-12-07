
from multilingual.pipeline import multilingual_pipeline

samples = [
    "Artificial Intelligence is changing the world!",
    "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റുന്നു!",
    "செயற்கை நுண்ணறிவு உலகை மாற்றுகிறது!"
]

for text in samples:
    print("\nOriginal:", text)

    result = multilingual_pipeline(text)

    print("Result:", result)
    print("-------------------------")
