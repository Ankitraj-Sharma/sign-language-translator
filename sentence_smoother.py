"""
Natural Sentence Grammar Smoother & Translation Formatter.
Converts rough, discrete sign gesture tokens into natural, fluent sentences
using heuristic grammatical transformations and optional LLM smoothing.
"""

from typing import List, Dict, Optional


class SentenceSmoother:
    """
    Transforms raw sign language token sequences into fluent natural conversational English and Hindi.
    """

    IDIOMATIC_MAPPINGS: Dict[str, Dict[str, str]] = {
        "HELLO HOW YOU": {
            "en": "Hello! How are you doing today?",
            "hi": "नमस्ते! आप कैसे हैं?"
        },
        "I WANT WATER": {
            "en": "I am thirsty, please give me some water.",
            "hi": "मुझे प्यास लगी है, कृपया मुझे पानी दें।"
        },
        "I LOVE YOU": {
            "en": "I love you with all my heart.",
            "hi": "मैं आपसे बहुत प्यार करता हूँ।"
        },
        "PLEASE HELP ME": {
            "en": "Please help me, I need assistance.",
            "hi": "कृपया मेरी मदद करें, मुझे सहायता चाहिए।"
        },
        "THANK YOU VERY MUCH": {
            "en": "Thank you very much for your kind help!",
            "hi": "आपकी सहायता के लिए बहुत-बहुत धन्यवाद!"
        },
        "GOOD MORNING": {
            "en": "Good morning! Wishing you a wonderful day.",
            "hi": "सुप्रभात! आपका दिन मंगलमय हो।"
        },
        "WHERE BATHROOM": {
            "en": "Could you please direct me to the restroom?",
            "hi": "शौचालय किस तरफ है, कृपया बताएंगे?"
        },
        "NICE MEET YOU": {
            "en": "It is very nice to meet you!",
            "hi": "आपसे मिलकर बहुत खुशी हुई!"
        }
    }

    def __init__(self) -> None:
        pass

    def smooth_tokens(self, tokens: List[str], target_lang: str = "en") -> str:
        """
        Converts token sequence to clean fluent text.
        """
        if not tokens:
            return ""

        raw_key = " ".join([t.strip().upper() for t in tokens if t.strip()])

        # Direct idiom matching
        for pattern, translations in self.IDIOMATIC_MAPPINGS.items():
            if pattern in raw_key:
                return translations.get(target_lang, translations["en"])

        # Heuristic grammar construction
        capitalized = [t.capitalize() for t in tokens]
        sentence = " ".join(capitalized)

        # Basic punctuation
        if any(w in raw_key for w in ["HOW", "WHERE", "WHAT", "WHO", "WHY"]):
            if not sentence.endswith("?"):
                sentence += "?"
        else:
            if not sentence.endswith("."):
                sentence += "."

        return sentence
