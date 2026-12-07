
from multilingual.claim_extraction import extract_claims

samples = [
    "India became independent in 1947. India is located in Asia. Its capital is New Delhi.",
    
    "ഇന്ത്യ 1947-ൽ സ്വാതന്ത്ര്യം നേടി. ഇന്ത്യ ഏഷ്യയിലാണ് സ്ഥിതി ചെയ്യുന്നത്.",
    
    "இந்தியா 1947 ஆம் ஆண்டு சுதந்திரம் பெற்றது. இந்தியா ஆசியாவில் அமைந்துள்ளது."
]

for sample in samples:
    print("\nOriginal Text:", sample)

    claims = extract_claims(sample)

    print("Extracted Claims:")

    for i, claim in enumerate(claims, start=1):
        print(f"{i}. {claim}")

    print("-------------------------")
