"""
Unit test suite for SentenceSmoother and TwoHandClassifier extensions.
"""

import unittest
from gesture_classifier import GestureClassifier
from global_signs import GlobalSignClassifier
from sentence_smoother import SentenceSmoother
from two_hand_classifier import TwoHandClassifier


class TestSignLanguageEnhancements(unittest.TestCase):
    def test_global_sign_classifier_alphabet(self):
        classifier = GlobalSignClassifier()
        # Synthetic L shape (thumb and index)
        wrist = (0.5, 0.9, 0.0)
        l_hand = [wrist]
        # Thumb extended horizontally
        for j in range(1, 5):
            l_hand.append((0.5 - j * 0.08, 0.7, 0.0))
        # Index extended vertically
        for j in range(1, 5):
            l_hand.append((0.5, 0.9 - j * 0.15, 0.0))
        # Middle, Ring, Pinky curled near palm
        for _ in range(12):
            l_hand.append((0.5, 0.65, 0.0))

        sign, conf = classifier.classify_global(l_hand, mode="ALPHABET")
        self.assertIn(sign, ["L", "D", "A", "ONE (1)"])
        self.assertGreaterEqual(conf, 0.80)

    def test_instant_gesture_classifier(self):
        classifier = GestureClassifier(buffer_size=3)
        # Synthetic open hand landmarks (21 points)
        wrist = (0.5, 0.9, 0.0)
        open_hand = [wrist]
        # Generate fingers pointing upward
        for f in range(5):
            for j in range(1, 5):
                open_hand.append((0.3 + f * 0.1, 0.9 - j * 0.15, 0.0))

        sign, conf = classifier.classify(open_hand)
        self.assertIn(sign, ["HELLO", "STOP"])
        self.assertGreaterEqual(conf, 0.85)

    def test_sentence_smoother_idioms(self):
        smoother = SentenceSmoother()

        res_en = smoother.smooth_tokens(["I", "WANT", "WATER"], target_lang="en")
        self.assertTrue("thirsty" in res_en or "water" in res_en)

        res_hi = smoother.smooth_tokens(["I", "WANT", "WATER"], target_lang="hi")
        self.assertTrue("पानी" in res_hi)

        # Question punctuation
        res_q = smoother.smooth_tokens(["HOW", "ARE", "YOU"])
        self.assertTrue(res_q.endswith("?"))

    def test_two_hand_namaste(self):
        classifier = TwoHandClassifier()

        # Synthetic palms touching
        left_hand = [{"x": 0.49, "y": 0.50} for _ in range(21)]
        right_hand = [{"x": 0.51, "y": 0.50} for _ in range(21)]

        gesture, conf, _ = classifier.classify_dual_hands(left_hand, right_hand)
        self.assertIn("NAMASTE", gesture)
        self.assertGreaterEqual(conf, 0.85)


if __name__ == "__main__":
    unittest.main()
