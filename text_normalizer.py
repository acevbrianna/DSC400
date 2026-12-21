"""Reusable cleanup for text and category labels."""


class TextNormalizer:
    def normalize(self, text):
        """Lowercase text and collapse whitespace. Preserve missing values."""
        if not isinstance(text, str):
            return text
        return " ".join(text.split()).casefold()
