from langchain_core.tools import tool
from app.tools.languages import SUPPORTED_LANGUAGES, LANGUAGE_NAMES


@tool
def detect_language(text: str) -> str:
    """Detect the language of the given text and return its name and confidence."""
    sample = text[:300]
    return f"DETECT_REQUEST: Identify the language of this text and return: language name, ISO code, confidence (high/medium/low), and any dialect notes.\nText: {sample}"


@tool
def translate_text(text: str, target_language: str, tone: str = "Standard") -> str:
    """Translate text to the target language with specified tone/style."""
    if target_language not in SUPPORTED_LANGUAGES and target_language not in SUPPORTED_LANGUAGES.values():
        return f"ERROR: '{target_language}' is not supported. Supported languages: {', '.join(LANGUAGE_NAMES[:10])}..."

    tone_instructions = {
        "Standard": "Use natural, everyday language appropriate for general use.",
        "Formal": "Use formal, professional language suitable for business or official documents.",
        "Casual": "Use casual, friendly conversational language as if speaking to a friend.",
        "Technical": "Use precise technical terminology, maintain all technical terms accurately.",
        "Literary": "Use elegant, expressive literary language preserving stylistic nuances.",
        "Simple (Easy to Read)": "Use simple vocabulary and short sentences for easy comprehension.",
    }

    instruction = tone_instructions.get(tone, tone_instructions["Standard"])

    return f"""TRANSLATE_REQUEST:
Target Language: {target_language}
Tone: {tone} — {instruction}
Text to translate: {text}

Provide:
1. The translation
2. Any important cultural notes if relevant
3. Alternative phrasings if applicable"""


@tool
def get_supported_languages(region: str = "all") -> str:
    """Get the list of supported languages, optionally filtered by region (asian/european/middle_east/all)."""
    from app.tools.languages import LANGUAGE_FAMILIES

    if region.lower() in ("asian", "asia"):
        langs = LANGUAGE_FAMILIES["🌏 Asian"]
        return f"Asian languages ({len(langs)}): " + ", ".join(langs)
    elif region.lower() in ("european", "europe"):
        langs = LANGUAGE_FAMILIES["🌍 European"]
        return f"European languages ({len(langs)}): " + ", ".join(langs)
    elif region.lower() in ("middle_east", "african", "middle east"):
        langs = LANGUAGE_FAMILIES["🌎 Middle East & African"]
        return f"Middle East & African languages ({len(langs)}): " + ", ".join(langs)
    else:
        total = len(SUPPORTED_LANGUAGES)
        return f"Total {total} supported languages: " + ", ".join(LANGUAGE_NAMES)


@tool
def explain_translation(original: str, translated: str, target_language: str) -> str:
    """Explain key translation choices, grammar differences, and cultural context between the original and translated text."""
    return f"""EXPLAIN_REQUEST:
Original: {original}
Translation ({target_language}): {translated}

Explain:
1. Key grammar differences between source and target language
2. Word choices and why they were selected
3. Any cultural nuances or idiomatic adaptations
4. Common mistakes to avoid in this language pair"""


@tool
def transliterate_text(text: str, target_language: str) -> str:
    """Provide romanized/transliterated version of text in the target language so it can be pronounced by English speakers."""
    return f"""TRANSLITERATE_REQUEST:
Language: {target_language}
Text: {text}

Provide:
1. The transliteration (romanized pronunciation guide)
2. Pronunciation tips for English speakers
3. Stress/accent marks if important"""
