import unittest

from signaldesk.analysis import analyze, classify_topic, duplicate_pairs, score_urgency
from signaldesk.models import Feedback


class AnalysisTests(unittest.TestCase):
    def test_topic_classification_uses_matching_theme(self):
        self.assertEqual(classify_topic("Invoice payment was charged twice"), "billing")
        self.assertEqual(classify_topic("A pleasant product experience"), "other")

    def test_urgency_returns_explanation_and_bounded_score(self):
        score, reasons = score_urgency("Urgent: our launch is blocked and the app crashed")
        self.assertEqual(score, 5)
        self.assertGreaterEqual(len(reasons), 1)
        self.assertIn("blocker language", reasons[0])

    def test_duplicate_candidates_are_ranked(self):
        items = [
            Feedback("A", "Please add PDF invoice export for billing"),
            Feedback("B", "Please add PDF invoice export for billing"),
            Feedback("C", "I like the color palette"),
        ]
        pairs = duplicate_pairs(items, threshold=0.5)
        self.assertEqual(len(pairs), 1)
        self.assertEqual((pairs[0].left.id, pairs[0].right.id), ("A", "B"))

    def test_analysis_keeps_original_feedback(self):
        feedback = Feedback("X", "The mobile app is slow")
        result = analyze([feedback])[0]
        self.assertIs(result.feedback, feedback)
        self.assertEqual(result.topic, "mobile")


if __name__ == "__main__":
    unittest.main()
