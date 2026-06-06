import re


def _simple_lemmatize(word):

    irregular_words = {
        "does": "do",
        "packages": "package",
        "bookings": "booking",
        "destinations": "destination",
        "tips": "tip",
        "maps": "map",
        "thanks": "thank",
    }

    if word in irregular_words:

        return irregular_words[word]

    if len(word) > 4 and word.endswith("ies"):

        return word[:-3] + "y"

    if len(word) > 4 and word.endswith("s"):

        return word[:-1]

    return word

def preprocess(text):

    # Convert to lowercase
    text = text.lower()

    # Tokenize without requiring external NLTK data files.
    tokens = re.findall(r"[a-z0-9]+", text)

    words = [_simple_lemmatize(word) for word in tokens]

    return " ".join(words)
