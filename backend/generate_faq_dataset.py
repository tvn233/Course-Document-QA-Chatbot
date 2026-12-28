
import json
from pathlib import Path
from itertools import product
from collections import Counter

BASE_DIR = Path(__file__).parent
FAQ_FILE = BASE_DIR / "faq.json"
OUTPUT_FILE = BASE_DIR / "faq_500_preview.json"

TARGET_COUNTS = {
    "Registration": 70,
    "Account": 50,
    "Academic Calendar": 40,
    "Tuition": 50,
    "Examination": 60,
    "Courses": 50,
    "Student Services": 50,
    "Graduation": 40,
    "Scholarships": 40,
    "Library": 50,
}

# Các chủ đề dùng để tạo câu hỏi mẫu.
TOPICS = {
    "Registration": [
        "course registration", "class enrollment",
        "online course registration", "course selection",
        "registration status", "registration procedure",
        "registration confirmation", "course withdrawal",
        "course changes", "registration requirements",
        "registration portal", "class schedule",
        "registration information", "enrollment records",
        "registration support", "available courses",
        "registration errors", "student enrollment",
        "course add requests", "course drop requests",
    ],
    "Account": [
        "student account", "password recovery",
        "username information", "account settings",
        "login problems", "account security",
        "password changes", "account access",
        "profile information", "account recovery",
        "login credentials", "account activation",
        "account updates", "student portal access",
        "forgotten passwords", "account verification",
        "login errors", "personal information",
        "account assistance", "account management",
    ],
    "Academic Calendar": [
        "semester dates", "academic year",
        "semester start", "semester end",
        "holiday schedule", "academic events",
        "registration dates", "study periods",
        "semester breaks", "important deadlines",
        "calendar updates", "orientation dates",
        "teaching periods", "academic schedule",
        "university events", "term dates",
        "calendar information", "course periods",
        "academic announcements", "study timetable",
    ],
    "Tuition": [
        "tuition payment", "payment status",
        "tuition invoices", "payment receipts",
        "payment methods", "tuition information",
        "payment confirmation", "fee statements",
        "tuition balance", "payment records",
        "financial support", "payment portal",
        "tuition questions", "billing information",
        "payment assistance", "fee information",
        "tuition transactions", "payment errors",
        "billing records", "tuition enquiries",
    ],
    "Examination": [
        "exam schedule", "examination timetable",
        "exam registration", "exam results",
        "exam preparation", "examination rules",
        "exam locations", "exam information",
        "assessment schedule", "exam records",
        "exam announcements", "exam support",
        "examination procedures", "test timetable",
        "exam requirements", "assessment results",
        "exam instructions", "exam queries",
        "examination updates", "test information",
    ],
    "Courses": [
        "course descriptions", "course prerequisites",
        "course materials", "course instructors",
        "course credits", "course assignments",
        "online learning", "course resources",
        "course availability", "course information",
        "course schedules", "course objectives",
        "course registration details", "class materials",
        "learning activities", "course requirements",
        "course completion", "course feedback",
        "course access", "learning resources",
    ],
    "Student Services": [
        "student support", "student counseling",
        "student identification", "campus services",
        "student activities", "support appointments",
        "student information", "student assistance",
        "campus facilities", "student requests",
        "student records", "student communication",
        "support services", "student guidance",
        "student enquiries", "campus information",
        "student wellbeing", "service appointments",
        "student documents", "student help",
    ],
    "Graduation": [
        "graduation requirements", "graduation application",
        "degree completion", "graduation ceremony",
        "graduation documents", "degree certificates",
        "graduation status", "academic completion",
        "graduation information", "degree records",
        "graduation procedures", "completion records",
        "graduation enquiries", "degree verification",
        "graduation preparation", "graduation support",
        "final academic records", "graduation notices",
        "degree information", "graduation applications",
    ],
    "Scholarships": [
        "scholarship information", "scholarship applications",
        "financial aid", "scholarship requirements",
        "scholarship documents", "application status",
        "scholarship enquiries", "financial assistance",
        "scholarship announcements", "application procedures",
        "scholarship records", "funding information",
        "scholarship support", "application documents",
        "financial support options", "scholarship updates",
        "student funding", "scholarship eligibility",
        "aid applications", "scholarship guidance",
    ],
    "Library": [
        "library membership", "library opening hours",
        "book borrowing", "book returns",
        "library resources", "online library",
        "library catalogue", "book reservations",
        "library assistance", "research materials",
        "library accounts", "digital resources",
        "library services", "study spaces",
        "library access", "book availability",
        "library enquiries", "reading materials",
        "library facilities", "research databases",
    ],
}

QUESTION_TEMPLATES = [
    "How can I get information about {topic}?",
    "Where can I find details about {topic}?",
    "What should students know about {topic}?",
    "How do students access information related to {topic}?",
    "Where should I ask questions about {topic}?",
    "How can students check their {topic}?",
]

def create_sample_answer(category, topic):
    return (
        f"This is a sample FAQ entry about {topic}. "
        f"Students should consult the relevant university office "
        f"or official student information channels for verified "
        f"information about {topic}."
    )

def main():
    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        original_faqs = json.load(file)

    if not isinstance(original_faqs, list):
        raise ValueError("FAQ data must be a JSON list.")

    generated_faqs = []
    existing_questions = {
        item["question"].strip().casefold()
        for item in original_faqs
    }

    for category, target in TARGET_COUNTS.items():
        current_count = sum(
            item["category"] == category
            for item in original_faqs
        )
        needed = target - current_count

        if needed < 0:
            raise ValueError(
                f"{category} already exceeds target {target}"
            )

        candidates = []
        for topic, template in product(
            TOPICS[category], QUESTION_TEMPLATES
        ):
            question = template.format(topic=topic)
            normalized = question.casefold()

            if normalized not in existing_questions:
                candidates.append({
                    "question": question,
                    "answer": create_sample_answer(
                        category, topic
                    ),
                    "category": category,
                    "source_reference":
                        "Synthetic FAQ dataset - testing only"
                })
                existing_questions.add(normalized)

        if len(candidates) < needed:
            raise ValueError(
                f"Not enough unique questions for {category}"
            )

        generated_faqs.extend(candidates[:needed])

    final_faqs = original_faqs + generated_faqs

    if len(final_faqs) != 500:
        raise ValueError(
            f"Expected 500 FAQs, got {len(final_faqs)}"
        )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            final_faqs,
            file,
            ensure_ascii=False,
            indent=4
        )

    counts = Counter(
        item["category"] for item in final_faqs
    )

    print("FAQ generation completed!")
    print("Original FAQs:", len(original_faqs))
    print("Generated FAQs:", len(generated_faqs))
    print("Total FAQs:", len(final_faqs))
    print("\nCategory distribution:")

    for category, count in sorted(counts.items()):
        print(f"{category}: {count}")

    print("\nOutput:", OUTPUT_FILE)

if __name__ == "__main__":
    main()
