
from multilingual.text_processing import preprocess_text

samples = [
    "Artificial Intelligence is changing the world!",
    "കൃത്രിമ ബുദ്ധി ലോകത്തെ മാറ്റുന്നു!",
    "செயற்கை நுண்ணறிவு உலகை மாற்றுகிறது!"
]

for sample in samples:
    print("Original:", sample)
    print("Cleaned:", preprocess_text(sample))
    print("----------------------")
