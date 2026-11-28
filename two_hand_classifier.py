"""
Two-Handed Gesture Kinematics & Classifier Engine.
Analyzes mutual distances, relative wrist orientations, and joint topology
between left and right hands to classify dual-hand signs like Namaste, Clap, and Help.
"""

import math
from typing import Dict, Any, List, Optional, Tuple


class TwoHandClassifier:
    """
    Evaluates biomechanical spatial relationships between Left and Right hands.
    """

    def __init__(self) -> None:
        pass

    @staticmethod
    def _get_xy(pt: Any) -> Tuple[float, float]:
        """Extract (x, y) safely from either dict or tuple/list."""
        if isinstance(pt, dict):
            return float(pt.get("x", 0.0)), float(pt.get("y", 0.0))
        return float(pt[0]), float(pt[1])

    @staticmethod
    def _euclidean_dist(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

    def classify_dual_hands(
        self,
        left_hand_lms: Any,
        right_hand_lms: Any
    ) -> Tuple[str, float, str]:
        """
        Calculates joint distances between hands.
        Returns: (gesture_name, confidence, explanation)
        """
        if not left_hand_lms or not right_hand_lms:
            return "SINGLE_HAND", 0.0, "Only one hand detected"

        # Key landmarks: 0: Wrist, 8: Index Tip, 12: Middle Tip
        lw = self._get_xy(left_hand_lms[0])
        rw = self._get_xy(right_hand_lms[0])

        l_index = self._get_xy(left_hand_lms[8])
        r_index = self._get_xy(right_hand_lms[8])

        l_middle = self._get_xy(left_hand_lms[12])
        r_middle = self._get_xy(right_hand_lms[12])

        wrist_dist = self._euclidean_dist(lw, rw)
        index_dist = self._euclidean_dist(l_index, r_index)
        middle_dist = self._euclidean_dist(l_middle, r_middle)

        # 1. NAMASTE / PRAYER (Palms joined, fingertips touching, wrists close)
        if index_dist < 0.08 and middle_dist < 0.08 and wrist_dist < 0.15:
            return "NAMASTE (GREETING)", 0.95, "Palms joined together at chest level"

        # 2. HOUSE / ROOF (Fingertips touching at an angle, wrists apart)
        if index_dist < 0.07 and wrist_dist > 0.25:
            return "HOUSE / ROOF", 0.91, "Fingertips meeting to form a pitched roof"

        # 3. CLAPPING (Wrists and palm centers in close proximity)
        if wrist_dist < 0.12 and middle_dist < 0.12:
            return "CLAPPING", 0.88, "Hands meeting for applause"

        # 4. TOGETHER / UNITY (Both fists or hands parallel and close)
        if wrist_dist < 0.18:
            return "TOGETHER (UNITY)", 0.85, "Hands moving in synchronized proximity"

        return "UNKNOWN_DUAL", 0.40, "Two hands active but unclassified"
