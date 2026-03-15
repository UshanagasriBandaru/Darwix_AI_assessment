import nltk

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

def split_sentences(text: str) -> list[str]:
    """Splits a paragraph into individual sentences."""
    return nltk.sent_tokenize(text)
