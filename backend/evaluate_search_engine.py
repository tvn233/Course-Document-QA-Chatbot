
import csv
import json
from pathlib import Path

from .search_engine import FAQSearchEngine

BASE_DIR = Path(__file__).parent
PROJECT_DIR = BASE_DIR.parent

# Load FAQ database
with open(BASE_DIR / "faq.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Load test questions from CSV
csv_path = PROJECT_DIR / "tests" / "test_questions.csv"

with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
    test_data = list(csv.DictReader(file))

search_engine = FAQSearchEngine(faqs, threshold=0.15)

correct_predictions = 0
total_questions = len(test_data)

out_of_domain_total = 0
correctly_rejected = 0

print("=" * 60)
print("TF-IDF SEARCH ENGINE EVALUATION")
print("=" * 60)

for index, test_case in enumerate(test_data, start=1):
    question = test_case["question"]
    expected_status = test_case["expected_status"].strip().lower()
    expected_category = (test_case.get("expected_category") or "").strip()

    result = search_engine.search(question)

    if expected_status == "rejected":
        out_of_domain_total += 1
        is_correct = result["status"] == "rejected"

        if is_correct:
            correctly_rejected += 1

    else:
        is_correct = (
            result["status"] == "success"
            and result.get("category") == expected_category
        )

    if is_correct:
        correct_predictions += 1

    predicted_category = (
        result.get("category", "OUT_OF_DOMAIN")
        if result["status"] == "success"
        else "OUT_OF_DOMAIN"
    )

    print(f"\nTest {index}")
    print("Question:", question)
    print("Expected:", expected_status, expected_category)
    print("Predicted:", result["status"], predicted_category)
    print("Confidence:", round(result["confidence"], 4))
    print("Result:", "PASS" if is_correct else "FAIL")

accuracy = (
    correct_predictions / total_questions
    if total_questions else 0
)

rejection_rate = (
    correctly_rejected / out_of_domain_total
    if out_of_domain_total else 0
)

print("\n" + "=" * 60)
print("EVALUATION SUMMARY")
print("=" * 60)

print(f"Total questions: {total_questions}")
print(f"Correct predictions: {correct_predictions}")
print(f"Failed predictions: {total_questions - correct_predictions}")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Out-of-domain questions: {out_of_domain_total}")
print(f"Correctly rejected: {correctly_rejected}")
print(f"Rejection rate: {rejection_rate * 100:.2f}%")
