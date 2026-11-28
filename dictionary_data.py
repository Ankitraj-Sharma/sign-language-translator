"""
Dictionary Data for Sign Language Recognition.
Defines supported signs, visual cues, categories, and instructions for users.
"""

from typing import TypedDict


class SignEntry(TypedDict):
    label: str
    category: str
    emoji: str
    meaning: str
    how_to_perform: str
    finger_status: str


SIGN_DICTIONARY: dict[str, SignEntry] = {
    # ── Common Words & Phrases ──────────────────────────────────────────
    "HELLO": {
        "label": "HELLO",
        "category": "Greetings",
        "emoji": "👋",
        "meaning": "Friendly greeting or salutation",
        "how_to_perform": "Open palm with all 5 fingers fully extended and spread out facing the camera.",
        "finger_status": "All 5 fingers extended up",
    },
    "THANK YOU": {
        "label": "THANK YOU",
        "category": "Greetings",
        "emoji": "🙏",
        "meaning": "Expression of gratitude",
        "how_to_perform": "Flat open hand tilted slightly forward from near the chin towards the screen.",
        "finger_status": "All fingers together, angled towards viewer",
    },
    "YES": {
        "label": "YES",
        "category": "Responses",
        "emoji": "👍",
        "meaning": "Agreement or affirmation",
        "how_to_perform": "Make a fist with your thumb pointing upright (Thumbs Up).",
        "finger_status": "Thumb UP, other 4 fingers curled in fist",
    },
    "NO": {
        "label": "NO",
        "category": "Responses",
        "emoji": "👎",
        "meaning": "Disagreement, refusal, or negation",
        "how_to_perform": "Fist with thumb pointing directly downwards (Thumbs Down).",
        "finger_status": "Thumb DOWN, other 4 fingers curled in fist",
    },
    "I LOVE YOU": {
        "label": "I LOVE YOU",
        "category": "Expressions",
        "emoji": "🤟",
        "meaning": "Universal ASL symbol for 'I Love You'",
        "how_to_perform": "Extend Thumb, Index, and Pinky fingers while keeping Middle and Ring fingers curled.",
        "finger_status": "Thumb, Index, Pinky extended; Middle, Ring curled",
    },
    "PEACE / VICTORY": {
        "label": "PEACE / VICTORY",
        "category": "Expressions",
        "emoji": "✌️",
        "meaning": "Peace sign, victory, or number 2",
        "how_to_perform": "Extend Index and Middle fingers in a V shape; keep Thumb, Ring, Pinky curled.",
        "finger_status": "Index & Middle extended in V; others curled",
    },
    "OKAY": {
        "label": "OKAY",
        "category": "Responses",
        "emoji": "👌",
        "meaning": "Approval, agreement, everything is fine",
        "how_to_perform": "Form a circle with Thumb and Index tip; extend Middle, Ring, Pinky up.",
        "finger_status": "Thumb + Index circle; 3 fingers extended",
    },
    "HELP": {
        "label": "HELP",
        "category": "Emergency & Needs",
        "emoji": "🆘",
        "meaning": "Urgent request for assistance or aid",
        "how_to_perform": "Closed fist held straight or resting on an open flat palm.",
        "finger_status": "Tight fist held at chest level",
    },
    "STOP": {
        "label": "STOP",
        "category": "Emergency & Needs",
        "emoji": "🛑",
        "meaning": "Cease action, wait, or halt",
        "how_to_perform": "Hold an open vertical palm facing directly outward towards the camera.",
        "finger_status": "Vertical palm, fingers straight up",
    },
    "WATER": {
        "label": "WATER",
        "category": "Emergency & Needs",
        "emoji": "💧",
        "meaning": "Requesting drinking water",
        "how_to_perform": "Form a 'W' shape with Index, Middle, and Ring fingers extended upright.",
        "finger_status": "Index, Middle, Ring extended ('W' sign)",
    },
    "SUPER / CALL ME": {
        "label": "SUPER / CALL ME",
        "category": "Expressions",
        "emoji": "🤙",
        "meaning": "Shaka / Call me / Chill sign",
        "how_to_perform": "Extend Thumb and Pinky outward while keeping 3 middle fingers curled in fist.",
        "finger_status": "Thumb and Pinky extended; others curled",
    },
    "POINT / YOU": {
        "label": "POINT / YOU",
        "category": "Pronouns",
        "emoji": "👉",
        "meaning": "Referencing person, object, or direction",
        "how_to_perform": "Extend only the Index finger; keep Thumb and other fingers curled.",
        "finger_status": "Index pointing; others curled",
    },
    # ── Numbers ─────────────────────────────────────────────────────────
    "ONE (1)": {
        "label": "ONE (1)",
        "category": "Numbers",
        "emoji": "1️⃣",
        "meaning": "Number 1",
        "how_to_perform": "Extend only the Index finger pointing straight up.",
        "finger_status": "Index up only",
    },
    "TWO (2)": {
        "label": "TWO (2)",
        "category": "Numbers",
        "emoji": "2️⃣",
        "meaning": "Number 2",
        "how_to_perform": "Extend Index and Middle fingers straight up together.",
        "finger_status": "Index & Middle up",
    },
    "THREE (3)": {
        "label": "THREE (3)",
        "category": "Numbers",
        "emoji": "3️⃣",
        "meaning": "Number 3",
        "how_to_perform": "Extend Thumb, Index, and Middle fingers up.",
        "finger_status": "Thumb, Index, Middle extended",
    },
    "FOUR (4)": {
        "label": "FOUR (4)",
        "category": "Numbers",
        "emoji": "4️⃣",
        "meaning": "Number 4",
        "how_to_perform": "Extend all four fingers (Index, Middle, Ring, Pinky) with thumb tucked.",
        "finger_status": "4 fingers up; Thumb tucked",
    },
    "FIVE (5)": {
        "label": "FIVE (5)",
        "category": "Numbers",
        "emoji": "5️⃣",
        "meaning": "Number 5",
        "how_to_perform": "Extend all 5 fingers open wide.",
        "finger_status": "All 5 fingers open wide",
    },
    "FIST / ZERO (0)": {
        "label": "FIST / ZERO (0)",
        "category": "Numbers",
        "emoji": "0️⃣",
        "meaning": "Number 0 or resting state",
        "how_to_perform": "Close all fingers into a tight fist.",
        "finger_status": "All 5 fingers curled",
    },
    "NAMASTE (GREETING)": {
        "label": "NAMASTE (GREETING)",
        "category": "Greetings",
        "emoji": "🙏",
        "meaning": "Traditional Indian respect & greeting salutation",
        "how_to_perform": "Join both palms together flat at chest level.",
        "finger_status": "Both palms touching together",
    },
    "HOUSE / ROOF": {
        "label": "HOUSE / ROOF",
        "category": "Expressions",
        "emoji": "🏠",
        "meaning": "Home, shelter, or roof structure",
        "how_to_perform": "Touch fingertips together at an angle while keeping wrists apart.",
        "finger_status": "Fingertips meeting to form a pitched roof",
    },
    "CLAPPING": {
        "label": "CLAPPING",
        "category": "Expressions",
        "emoji": "👏",
        "meaning": "Applause, celebration, or praise",
        "how_to_perform": "Meet palms together repeatedly or hold close.",
        "finger_status": "Wrists and palms close together",
    },
    # ── Universal Fingerspelling Alphabet (ASL / ISL / International) ──
    "A": {
        "label": "A",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🅰️",
        "meaning": "Letter A",
        "how_to_perform": "Make a fist with thumb held straight along the side of index finger.",
        "finger_status": "Fist with upright thumb at side",
    },
    "B": {
        "label": "B",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🅱️",
        "meaning": "Letter B",
        "how_to_perform": "Hold all 4 fingers straight up touching together, with thumb tucked across palm.",
        "finger_status": "4 fingers upright, thumb tucked",
    },
    "C": {
        "label": "C",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🗜️",
        "meaning": "Letter C",
        "how_to_perform": "Curve fingers and thumb into a semicircular C shape.",
        "finger_status": "Curved hand forming C shape",
    },
    "D": {
        "label": "D",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇩",
        "meaning": "Letter D",
        "how_to_perform": "Index pointing straight up while thumb touches tips of middle, ring, pinky.",
        "finger_status": "Index up, other digits looped",
    },
    "E": {
        "label": "E",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇪",
        "meaning": "Letter E",
        "how_to_perform": "Curl all fingers down with fingertips resting along top edge of thumb.",
        "finger_status": "All 4 fingertips resting on thumb",
    },
    "F": {
        "label": "F",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇫",
        "meaning": "Letter F",
        "how_to_perform": "Touch thumb and index tip in a circle; extend middle, ring, and pinky straight up.",
        "finger_status": "Thumb-Index circle, 3 fingers up",
    },
    "I": {
        "label": "I",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "ℹ️",
        "meaning": "Letter I",
        "how_to_perform": "Extend only the pinky finger straight up; keep other 3 fingers and thumb curled.",
        "finger_status": "Pinky upright only",
    },
    "L": {
        "label": "L",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇱",
        "meaning": "Letter L",
        "how_to_perform": "Extend thumb horizontally and index finger vertically to make an 'L' shape.",
        "finger_status": "Thumb & Index at 90-degree angle",
    },
    "O": {
        "label": "O",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "⭕",
        "meaning": "Letter O",
        "how_to_perform": "Touch all fingertips to the tip of your thumb to form an O circle.",
        "finger_status": "All fingers curved to form O",
    },
    "U": {
        "label": "U",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇺",
        "meaning": "Letter U",
        "how_to_perform": "Extend index and middle fingers together pointing up; thumb tucked.",
        "finger_status": "Index & Middle held tightly together",
    },
    "V": {
        "label": "V",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "✌️",
        "meaning": "Letter V",
        "how_to_perform": "Extend index and middle fingers in a separated V shape.",
        "finger_status": "Index & Middle in V shape",
    },
    "W": {
        "label": "W",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇼",
        "meaning": "Letter W",
        "how_to_perform": "Extend index, middle, and ring fingers in a W shape; thumb across pinky.",
        "finger_status": "3 fingers spread in W shape",
    },
    "Y": {
        "label": "Y",
        "category": "Universal Alphabet (A-Z)",
        "emoji": "🇾",
        "meaning": "Letter Y",
        "how_to_perform": "Extend thumb and pinky outward (hang loose / shaka hand shape).",
        "finger_status": "Thumb & Pinky extended wide",
    },
}


def get_categories() -> list[str]:
    """Return all unique sign categories in presentation order."""
    cats = []
    for entry in SIGN_DICTIONARY.values():
        c = entry["category"]
        if c not in cats:
            cats.append(c)
    return cats


def get_signs_by_category(category: str) -> list[SignEntry]:
    """Return all entries belonging to a specific category."""
    return [entry for entry in SIGN_DICTIONARY.values() if entry["category"] == category]
