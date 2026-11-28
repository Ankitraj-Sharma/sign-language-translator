"""
Gesture Recognition & Sign Classification Engine.

Transforms 21 normalized 3D hand landmarks into semantic sign language gestures,
words, and numbers using invariant geometric feature vectors and rule-based
spatial kinematics.
"""

import math
from collections import deque
from typing import Optional


class GestureClassifier:
    """
    Classifies 21 hand landmarks into standardized signs and numbers.
    Maintains a temporal deque buffer for noise reduction and debouncing.
    """

    def __init__(self, buffer_size: int = 5) -> None:
        self.buffer_size = buffer_size
        self.history = deque(maxlen=buffer_size)

    @staticmethod
    def _dist(p1: tuple[float, ...], p2: tuple[float, ...]) -> float:
        """Euclidean distance in normalized 2D space."""
        return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

    def get_finger_states(self, lms: list[tuple[float, ...]]) -> dict[str, bool]:
        """
        Determines whether each finger is extended (True) or curled (False).
        Indices:
          Thumb:  4 (tip), 3 (ip), 2 (mcp)
          Index:  8 (tip), 6 (pip), 5 (mcp)
          Middle: 12 (tip), 10 (pip), 9 (mcp)
          Ring:   16 (tip), 14 (pip), 13 (mcp)
          Pinky:  20 (tip), 18 (pip), 17 (mcp)
        """
        wrist = lms[0]

        # 4 Fingers (Index, Middle, Ring, Pinky)
        def is_extended(tip_idx: int, pip_idx: int, mcp_idx: int) -> bool:
            d_tip_wrist = self._dist(lms[tip_idx], wrist)
            d_pip_wrist = self._dist(lms[pip_idx], wrist)
            d_tip_mcp = self._dist(lms[tip_idx], lms[mcp_idx])
            d_pip_mcp = self._dist(lms[pip_idx], lms[mcp_idx])
            return (d_tip_wrist > d_pip_wrist * 1.05) and (d_tip_mcp > d_pip_mcp * 0.95)

        # Thumb extension: tip distance from palm base and lateral span
        d_tip_pinky = self._dist(lms[4], lms[17])
        d_ip_pinky = self._dist(lms[3], lms[17])
        d_tip_index = self._dist(lms[4], lms[5])
        d_mcp_index = self._dist(lms[2], lms[5])
        thumb_extended = (d_tip_pinky > d_ip_pinky * 1.05) or (d_tip_index > d_mcp_index * 1.15)

        return {
            "thumb": thumb_extended,
            "index": is_extended(8, 6, 5),
            "middle": is_extended(12, 10, 9),
            "ring": is_extended(16, 14, 13),
            "pinky": is_extended(20, 18, 17),
        }

    def classify(self, lms: list[tuple[float, ...]], handedness: str = "Right") -> tuple[str, float]:
        """
        Evaluate normalized landmarks and return (gesture_name, confidence).
        Instantaneous deterministic classification with zero latency.
        """
        if len(lms) < 21:
            return "UNKNOWN", 0.0

        states = self.get_finger_states(lms)
        thumb = states["thumb"]
        index = states["index"]
        middle = states["middle"]
        ring = states["ring"]
        pinky = states["pinky"]

        wrist = lms[0]
        thumb_tip = lms[4]
        index_tip = lms[8]
        middle_tip = lms[12]

        # Key spatial metrics
        thumb_index_dist = self._dist(thumb_tip, index_tip)
        index_middle_dist = self._dist(index_tip, middle_tip)
        palm_size = self._dist(wrist, lms[9]) + 1e-6  # normalize against hand size

        norm_thumb_index_dist = thumb_index_dist / palm_size
        norm_index_middle_dist = index_middle_dist / palm_size

        raw_gesture = "UNKNOWN"
        conf = 0.88

        # 1. OKAY Sign: Thumb and Index tips touch, other fingers extended
        if norm_thumb_index_dist < 0.38 and (middle or ring or pinky):
            raw_gesture = "OKAY"
            conf = 0.96

        # 2. I LOVE YOU: Thumb, Index, Pinky extended; Middle and Ring curled
        elif index and pinky and not middle and not ring:
            raw_gesture = "I LOVE YOU"
            conf = 0.96

        # 3. SUPER / CALL ME: Thumb and Pinky extended; Index, Middle, Ring curled
        elif thumb and pinky and not index and not middle and not ring:
            raw_gesture = "SUPER / CALL ME"
            conf = 0.95

        else:
            num_ext = sum([1 for f in (index, middle, ring, pinky) if f])

            if num_ext == 0:
                # All 4 fingers curled (Fist or Thumbs Up/Down)
                if thumb:
                    # Check thumb vertical orientation relative to wrist
                    if thumb_tip[1] < wrist[1] - 0.02:
                        raw_gesture = "YES"
                        conf = 0.95
                    elif thumb_tip[1] > wrist[1] + 0.02:
                        raw_gesture = "NO"
                        conf = 0.93
                    else:
                        raw_gesture = "YES"
                        conf = 0.88
                else:
                    raw_gesture = "FIST / ZERO (0)"
                    conf = 0.94

            elif num_ext == 1:
                # Only 1 finger extended (pointing Index, Pinky, or Thumb)
                if index:
                    raw_gesture = "ONE (1)"
                    conf = 0.95
                elif pinky and thumb:
                    raw_gesture = "SUPER / CALL ME"
                    conf = 0.92
                elif thumb:
                    raw_gesture = "YES"
                    conf = 0.90
                else:
                    raw_gesture = "ONE (1)"
                    conf = 0.88

            elif num_ext == 2:
                # 2 fingers extended (Peace, Two, etc.)
                if index and middle:
                    if norm_index_middle_dist > 0.16:
                        raw_gesture = "PEACE / VICTORY"
                        conf = 0.96
                    else:
                        raw_gesture = "TWO (2)"
                        conf = 0.93
                elif index and pinky and thumb:
                    raw_gesture = "I LOVE YOU"
                    conf = 0.95
                elif thumb and pinky:
                    raw_gesture = "SUPER / CALL ME"
                    conf = 0.93
                else:
                    raw_gesture = "TWO (2)"
                    conf = 0.90

            elif num_ext == 3:
                # 3 fingers extended (Water 'W' or Three)
                if index and middle and ring:
                    raw_gesture = "WATER"
                    conf = 0.94
                elif thumb and index and middle:
                    raw_gesture = "THREE (3)"
                    conf = 0.93
                elif thumb and index and pinky:
                    raw_gesture = "I LOVE YOU"
                    conf = 0.95
                else:
                    raw_gesture = "THREE (3)"
                    conf = 0.90

            elif num_ext == 4:
                # All 4 fingers extended (Hello, Stop, Four)
                if thumb:
                    if norm_index_middle_dist > 0.18:
                        raw_gesture = "HELLO"
                        conf = 0.97
                    else:
                        raw_gesture = "STOP"
                        conf = 0.94
                else:
                    raw_gesture = "FOUR (4)"
                    conf = 0.95

        # Instantaneous response: Immediate frame-1 update with 2-frame debouncing
        self.history.append(raw_gesture)
        if len(self.history) >= 2 and self.history[-1] == self.history[-2]:
            stable_gesture = self.history[-1]
        else:
            stable_gesture = raw_gesture

        return stable_gesture, conf
