from deep_translator import GoogleTranslator


def translate_text(text, source_lang, target_lang):
    """
    Translate text from source language to target language.
    """

    try:
        translator = GoogleTranslator(
            source=source_lang,
            target=target_lang
        )

        return translator.translate(text)

    except Exception:
        return "❌ Translation failed. Please check your internet connection and try again."