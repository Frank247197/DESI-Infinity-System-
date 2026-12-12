"""ATLAS UKRC - Language Support (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

class LanguageSupport:
    def __init__(self) -> None:
        self.translations: Dict[str, Dict[str, str]] = {
            "es": {"hello": "hola", "question": "pregunta"},
            "fr": {"hello": "bonjour", "question": "question"}
        }

    def translate(self, text: str, target_lang: str) -> str:
        lang = target_lang.lower()
        if lang not in self.translations:
            return f"ERROR: Language '{target_lang}' not supported."
            
        text_lower = text.lower()
        return self.translations[lang].get(text_lower, text)

def self_test() -> bool:
    support = LanguageSupport()
    assert support.translate("hello", "es") == "hola"
    assert support.translate("question", "fr") == "question"
    assert "ERROR" in support.translate("hello", "de")
    print("language_support: OK")
    return True

if __name__ == "__main__": self_test()
