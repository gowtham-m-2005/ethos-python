from src.pipeline import EthosPipeline

pipeline = EthosPipeline()

test_cases = [
    ("Heart transplant organ", "MEDICAL_EXPRESS"),
    ("Burning building rescue", "URGENT"),
    ("Box of glass vases", "FRAGILE"),
    ("Frozen fish", "FOOD_EXPRESS"),
    ("Sofa set", "HEAVY_DUTY"),
    ("Water bottles", "ESSENTIAL_DELIVERY"),
]

print("Verifying New Domains...")
for desc, expected in test_cases:
    decision = pipeline.process(desc)
    actual = decision.context.domain.value
    status = "PASS" if actual == expected else "FAIL"
    print(f"[{status}] Input: '{desc}' -> Expected: {expected}, Got: {actual}")

print("\nDone.")
