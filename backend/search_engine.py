
import math
import re
from collections import Counter, defaultdict


DEFAULT_CONFIDENCE_THRESHOLD = 0.15
DEFAULT_TOP_K = 3

ENGLISH_STOP_WORDS = {
    "a", "an", "the", "and", "or", "but",
    "is", "are", "was", "were", "be", "been",
    "being", "to", "of", "in", "on", "at",
    "for", "from", "by", "with", "about",
    "as", "into", "through", "during",
    "how", "what", "when", "where", "who",
    "why", "which", "can", "could", "would",
    "should", "do", "does", "did", "have",
    "has", "had", "i", "you", "we", "they",
    "he", "she", "it", "my", "your", "our",
    "their", "this", "that", "these", "those"
}
PHRASE_ALIASES = [
    ("signing up", "register"),
    ("sign up", "register"),
    ("signing in", "login"),
    ("sign in", "login"),
    ("logged into", "login"),
    ("log into", "login"),
    ("log in", "login"),
    ("academic schedule", "academic calendar"),
    ("school year", "academic calendar"),
    ("important dates", "academic calendar"),
    ("examination dates", "exam schedule"),
    ("exam dates", "exam schedule"),
    ("test schedules", "exam schedule"),
    ("test schedule", "exam schedule"),
]
WORD_ALIASES = {
    "enroll": "register",
    "enrolling": "register",
    "enrollment": "register",
    "joining": "register",
    "join": "register",
    "select": "register",
    "selecting": "register",
    "selection": "register",

    "classes": "course",
    "class": "course",
    "subjects": "course",
    "subject": "course",
    "courses": "course",

    "examination": "exam",
    "examinations": "exam",
    "exams": "exam",
    "tests": "exam",
    "test": "exam",

    "timetable": "schedule",

    "fees": "tuition",
    "fee": "tuition",

    "payments": "pay",
    "payment": "pay",
    "paying": "pay",
    "settle": "pay",
}
DOMAIN_TERMS = {
    "register",
    "course",
    "student",
    "account",
    "password",
    "login",
    "tuition",
    "pay",
    "exam",
    "schedule",
    "calendar",
    "academic",
    "semester",
    "portal",
}

def tokenize(text):
    text = text.lower()

    for original, replacement in PHRASE_ALIASES:
        pattern = r"\b" + re.escape(original) + r"\b"
        text = re.sub(pattern, replacement, text)

    words = re.findall(r"(?u)\b\w\w+\b", text)

    words = [
        WORD_ALIASES.get(word, word)
        for word in words
    ]

    words = [
        word for word in words
        if word not in ENGLISH_STOP_WORDS
    ]

    bigrams = [
        f"{words[i]} {words[i + 1]}"
        for i in range(len(words) - 1)
    ]

    return words + bigrams

class FAQSearchEngine:

    def __init__(
        self,
        faqs,
        threshold=DEFAULT_CONFIDENCE_THRESHOLD
    ):
        if not faqs:
            raise ValueError("FAQ knowledge base cannot be empty")

        self.faqs = faqs
        self.threshold = threshold

        self.questions = [
            faq["question"] for faq in faqs
        ]

        self.documents = [
            tokenize(question)
            for question in self.questions
        ]

        self.document_count = len(self.documents)

        self.idf = self._calculate_idf()
        self.tfidf_vectors = [
            self._calculate_tfidf(document)
            for document in self.documents
        ]

    def _calculate_idf(self):

        document_frequency = Counter()

        for document in self.documents:
            document_frequency.update(set(document))

        return {
            term: math.log(
                (1 + self.document_count) /
                (1 + frequency)
            ) + 1
            for term, frequency in document_frequency.items()
        }

    def _calculate_tfidf(self, tokens):

        term_frequency = Counter(tokens)
        total_terms = len(tokens)

        vector = {}

        for term, count in term_frequency.items():
            tf = count / total_terms
            idf = self.idf.get(term, 0.0)
            vector[term] = tf * idf

        norm = math.sqrt(
            sum(value ** 2 for value in vector.values())
        )

        if norm > 0:
            vector = {
                term: value / norm
                for term, value in vector.items()
            }

        return vector

    @staticmethod
    def _cosine_similarity(vector_a, vector_b):

        if len(vector_a) > len(vector_b):
            vector_a, vector_b = vector_b, vector_a

        return sum(
            value * vector_b.get(term, 0.0)
            for term, value in vector_a.items()
        )

    def search(self, user_question, top_k=DEFAULT_TOP_K):

        if not isinstance(user_question, str):
            raise ValueError("Question must be a string")

        user_question = user_question.strip()

        if not user_question:
            raise ValueError("Question cannot be empty")

        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError("top_k must be a positive integer")

        question_tokens = tokenize(user_question)
        question_vector = self._calculate_tfidf(question_tokens)

        similarity_scores = [
            self._cosine_similarity(
                question_vector,
                document_vector
            )
            for document_vector in self.tfidf_vectors
        ]

        ranked_indices = sorted(
            range(len(similarity_scores)),
            key=lambda index: similarity_scores[index],
            reverse=True
        )

        top_indices = ranked_indices[:top_k]

        top_results = []

        for index in top_indices:
            faq = self.faqs[index]

            top_results.append({
                "question": faq["question"],
                "answer": faq["answer"],
                "category": faq["category"],
                "source_reference": faq["source_reference"],
                "score": float(similarity_scores[index])
            })

        confidence = top_results[0]["score"]
        has_domain_term = any(
            token in DOMAIN_TERMS
            for token in question_tokens
        )
        if not has_domain_term or confidence < self.threshold:
            return {
                "status": "rejected",
                "message": "Sorry, I could not find a sufficiently relevant answer.",
                "confidence": confidence,
                "threshold": self.threshold,
                "rejection_reason": (
                    "out_of_domain"
                    if not has_domain_term
                    else "low_confidence"
                ),
                "top_results": top_results
            }
        best_result = top_results[0]

        return {
            "status": "success",
            "question": best_result["question"],
            "answer": best_result["answer"],
            "category": best_result["category"],
            "source_reference": best_result["source_reference"],
            "confidence": confidence,
            "threshold": self.threshold,
            "top_results": top_results
        }
