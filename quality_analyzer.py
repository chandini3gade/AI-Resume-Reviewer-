ACTION_VERBS = [
    "developed",
    "created",
    "designed",
    "implemented",
    "managed",
    "built",
    "improved",
    "analyzed",
    "organized",
    "led",
    "optimized",
    "automated",
    "achieved",
    "delivered",
    "engineered"
]


WEAK_WORDS = [
    "worked on",
    "helped",
    "responsible for",
    "involved in",
    "did",
    "good at",
    "hardworking",
    "team player"
]


def analyze_action_verbs(text):
    text = text.lower()

    found_verbs = []

    for verb in ACTION_VERBS:
        if verb in text:
            found_verbs.append(verb)

    return found_verbs


def detect_weak_words(text):
    text = text.lower()

    found_weak_words = []

    for word in WEAK_WORDS:
        if word in text:
            found_weak_words.append(word)

    return found_weak_words

