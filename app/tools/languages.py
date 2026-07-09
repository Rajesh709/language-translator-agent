SUPPORTED_LANGUAGES = {
    "Afrikaans": "af", "Albanian": "sq", "Arabic": "ar", "Armenian": "hy",
    "Azerbaijani": "az", "Basque": "eu", "Belarusian": "be", "Bengali": "bn",
    "Bosnian": "bs", "Bulgarian": "bg", "Catalan": "ca", "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW", "Croatian": "hr", "Czech": "cs", "Danish": "da",
    "Dutch": "nl", "English": "en", "Estonian": "et", "Filipino": "tl",
    "Finnish": "fi", "French": "fr", "Galician": "gl", "Georgian": "ka",
    "German": "de", "Greek": "el", "Gujarati": "gu", "Haitian Creole": "ht",
    "Hebrew": "he", "Hindi": "hi", "Hungarian": "hu", "Icelandic": "is",
    "Indonesian": "id", "Irish": "ga", "Italian": "it", "Japanese": "ja",
    "Kannada": "kn", "Kazakh": "kk", "Korean": "ko", "Latvian": "lv",
    "Lithuanian": "lt", "Macedonian": "mk", "Malay": "ms", "Malayalam": "ml",
    "Maltese": "mt", "Marathi": "mr", "Nepali": "ne", "Norwegian": "no",
    "Persian": "fa", "Polish": "pl", "Portuguese": "pt", "Punjabi": "pa",
    "Romanian": "ro", "Russian": "ru", "Serbian": "sr", "Sinhala": "si",
    "Slovak": "sk", "Slovenian": "sl", "Spanish": "es", "Swahili": "sw",
    "Swedish": "sv", "Tamil": "ta", "Telugu": "te", "Thai": "th",
    "Turkish": "tr", "Ukrainian": "uk", "Urdu": "ur", "Uzbek": "uz",
    "Vietnamese": "vi", "Welsh": "cy", "Xhosa": "xh", "Yoruba": "yo",
    "Zulu": "zu",
}

LANGUAGE_NAMES = list(SUPPORTED_LANGUAGES.keys())

TONE_OPTIONS = ["Standard", "Formal", "Casual", "Technical", "Literary", "Simple (Easy to Read)"]

LANGUAGE_FAMILIES = {
    "🌏 Asian": ["Hindi", "Bengali", "Tamil", "Telugu", "Kannada", "Malayalam", "Gujarati",
                  "Marathi", "Punjabi", "Urdu", "Japanese", "Korean", "Chinese (Simplified)",
                  "Chinese (Traditional)", "Thai", "Vietnamese", "Indonesian", "Malay",
                  "Filipino", "Nepali", "Sinhala"],
    "🌍 European": ["English", "French", "German", "Spanish", "Italian", "Portuguese",
                     "Russian", "Dutch", "Polish", "Swedish", "Norwegian", "Danish",
                     "Finnish", "Greek", "Czech", "Romanian", "Ukrainian", "Bulgarian",
                     "Hungarian", "Croatian", "Slovak", "Slovenian", "Serbian",
                     "Estonian", "Latvian", "Lithuanian", "Albanian", "Macedonian",
                     "Bosnian", "Catalan", "Galician", "Welsh", "Irish", "Maltese",
                     "Icelandic", "Belarusian"],
    "🌎 Middle East & African": ["Arabic", "Hebrew", "Persian", "Turkish", "Georgian",
                                   "Armenian", "Azerbaijani", "Kazakh", "Uzbek",
                                   "Swahili", "Xhosa", "Yoruba", "Zulu", "Afrikaans",
                                   "Basque", "Haitian Creole"],
}
