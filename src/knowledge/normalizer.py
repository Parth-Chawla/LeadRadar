import re


class TextNormalizer:

    @staticmethod
    def normalize(text):

        if text is None:
            return ""

        text = str(text)

        text = text.lower()

        text = text.strip()

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text