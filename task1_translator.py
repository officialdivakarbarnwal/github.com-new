"""
TASK 1: Language Translation Tool
----------------------------------
Yeh ek simple console-based translation tool hai.
Library: deep-translator (free, koi API key nahi chahiye)

Install karne ke liye apne computer ke terminal me likhein:
    pip install deep-translator

Phir is file ko run karein:
    python task1_translator.py
"""

from deep_translator import GoogleTranslator


def show_supported_languages():
    """Kuch common languages dikhata hai (full list bhi available hai)."""
    print("\nKuch common language codes:")
    print("  en = English")
    print("  hi = Hindi")
    print("  fr = French")
    print("  es = Spanish")
    print("  de = German")
    print("  ar = Arabic")
    print("  zh-CN = Chinese (Simplified)")
    print("  ja = Japanese")
    print()


def translate_text(text, source_lang, target_lang):
    """Translation API ko call karke translated text return karta hai."""
    try:
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
        return translated
    except Exception as e:
        return f"Error: {e}"


def main():
    print("=" * 50)
    print("   LANGUAGE TRANSLATION TOOL")
    print("=" * 50)

    show_supported_languages()

    while True:
        text = input("Enter text to translate (or 'exit' to quit): ").strip()
        if text.lower() == "exit":
            print("Goodbye!")
            break

        source_lang = input("Source language code (e.g. en, hi, or 'auto' for auto-detect): ").strip()
        target_lang = input("Target language code (e.g. hi, fr, es): ").strip()

        result = translate_text(text, source_lang, target_lang)

        print("\n--- Translated Text ---")
        print(result)
        print("------------------------\n")


if __name__ == "__main__":
    main()
