
import json
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQChatbot:

    def __init__(self):
        # Load FAQ dataset
        faq_path = Path(__file__).parent / "data" / "faqs.json"

        with open(faq_path, "r", encoding="utf-8") as file:
            self.faqs = json.load(file)

        # Extract FAQ questions
        self.questions = [faq["question"] for faq in self.faqs]

        # Convert questions into TF-IDF vectors
        self.vectorizer = TfidfVectorizer(
            preprocessor=self.preprocess_text,
            ngram_range=(1, 2)
        )

        self.question_vectors = self.vectorizer.fit_transform(
            self.questions
        )

    @staticmethod
    def preprocess_text(text):
        """Clean and normalize user input."""
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def get_response(self, user_question):
        """Find the most similar FAQ and return its answer."""

        if not user_question.strip():
            return {
                "answer": "Please enter a question!",
                "confidence": 0.0,
                "matched_question": None
            }

        # Convert user question into a TF-IDF vector
        user_vector = self.vectorizer.transform([user_question])

        # Calculate similarity scores
        similarity_scores = cosine_similarity(
            user_vector,
            self.question_vectors
        )[0]

        # Find the best matching FAQ
        best_index = similarity_scores.argmax()
        best_score = float(similarity_scores[best_index])

        # Reject unrelated questions
        if best_score < 0.15:
            return {
                "answer": "Sorry, I couldn't find a relevant answer. Please try asking another Python-related question.",
                "confidence": best_score,
                "matched_question": None
            }

        return {
            "answer": self.faqs[best_index]["answer"],
            "confidence": best_score,
            "matched_question": self.questions[best_index]
        }
