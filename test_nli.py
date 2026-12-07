
from nli_checker import check_claim_nli

reference = """
Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep Learning uses neural networks to learn from data.
"""

claim = "Machine Learning is a subset of Artificial Intelligence."

result = check_claim_nli(reference, claim)

print("\nNLI Result:")
print("Status:", result["status"])
print("Confidence Scores:", result["scores"])
print("Evidence:", result["evidence"])
