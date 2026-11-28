"""
Unit test suite for SentenceSmoother and TwoHandClassifier extensions.
"""

from sentence_smoother import SentenceSmoother
from two_hand_classifier import TwoHandClassifier


def test_sentence_smoother_idioms():
    smoother = SentenceSmoother()

    res_en = smoother.smooth_tokens(["I", "WANT", "WATER"], target_lang="en")
    assert "thirsty" in res_en or "water" in res_en

    res_hi = smoother.smooth_tokens(["I", "WANT", "WATER"], target_lang="hi")
    assert "पानी" in res_hi

    # Question punctuation
    res_q = smoother.smooth_tokens(["HOW", "ARE", "YOU"])
    assert res_q.endswith("?")


def test_two_hand_namaste():
    classifier = TwoHandClassifier()

    # Synthetic palms touching
    left_hand = [{"x": 0.49, "y": 0.50} for _ in range(21)]
    right_hand = [{"x": 0.51, "y": 0.50} for _ in range(21)]

    gesture, conf, _ = classifier.classify_dual_hands(left_hand, right_hand)
    assert "NAMASTE" in gesture
    assert conf >= 0.85


if __name__ == "__main__":
    test_sentence_smoother_idioms()
    test_two_hand_namaste()
    print("All enhancement unit tests passed successfully!")
