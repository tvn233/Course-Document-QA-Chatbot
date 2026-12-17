
import json
from pathlib import Path
from .search_engine import FAQSearchEngine

BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "faq.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

with open(BASE_DIR / "evaluation_questions.json", "r", encoding="utf-8") as file:
    test_data = json.load(file)

thresholds = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]

print("=" * 75)
print("CONFIDENCE THRESHOLD EXPERIMENT")
print("=" * 75)

for threshold in thresholds:

    engine = FAQSearchEngine(faqs, threshold=threshold)

    correct = 0
    rejected_count = 0
    out_of_domain_total = 0
    correctly_rejected = 0

    for item in test_data:

        result = engine.search(item["question"])
        expected = item["expected_category"]

        if expected == "OUT_OF_DOMAIN":
            out_of_domain_total += 1

            if result["status"] == "rejected":
                correctly_rejected += 1
                correct += 1

        else:
            if result["status"] == "success":
                if result["category"] == expected:
                    correct += 1

        if result["status"] == "rejected":
            rejected_count += 1

    accuracy = correct / len(test_data) * 100

    rejection_rate = (
        correctly_rejected / out_of_domain_total * 100
        if out_of_domain_total else 0
    )

    print(f"\nThreshold: {threshold}")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Rejected questions: {rejected_count}")
    print(f"Out-of-domain rejection rate: {rejection_rate:.2f}%")
