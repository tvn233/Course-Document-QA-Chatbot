
import json
from pathlib import Path

from .search_engine import FAQSearchEngine

faq_path = Path(__file__).parent / "faq.json"

with open(faq_path, "r", encoding="utf-8") as file:
    faqs = json.load(file)

search_engine = FAQSearchEngine(
    faqs,
    threshold=0.15
)
test_questions = [
    "How can I register for a course?",
    "I forgot my student password",
    "When does the semester begin?",
    "How can I pay for university?",
    "I want to change my current password while logged in",
    "What is the weather today?"
]


for question in test_questions:
    print("\n" + "=" * 60)
    print("Question:", question)

    result = search_engine.search(question, top_k=3)

    print("Status:", result["status"])
    print("Confidence:", round(result["confidence"], 4))

    if result["status"] == "success":
        print("\nBest Match:")
        print("Question:", result["question"])
        print("Answer:", result["answer"])

    else:
        print("Message:", result["message"])

    print("\nTop-3 Search Results:")

    matched_results = [
        item for item in result["top_results"]
        if item["score"] > 0
    ]

    if not matched_results:
        print("No relevant FAQ found.")
    else:
        for rank, item in enumerate(matched_results, start=1):
            print(f"\nRank {rank}")
            print("Question:", item["question"])
            print("Score:", round(item["score"], 4))
            print("Category:", item["category"])

print("\n" + "=" * 60)
print("INPUT VALIDATION TESTS")

invalid_inputs = [
    ("Empty question", "", 3),
    ("Whitespace question", "   ", 3),
    ("Non-string question", 123, 3),
    ("Invalid top_k", "How do I register for a course?", 0)
]

for test_name, question, top_k in invalid_inputs:
    try:
        search_engine.search(question, top_k=top_k)
        print(f"{test_name}: FAILED - No exception raised")
    except ValueError as error:
        print(f"{test_name}: PASSED - {error}")

