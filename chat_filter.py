import re

BLOCKED_WORDS = {
    "dumb",
    "idiot",
    "stupid",
    "moron",
    "fuck",
    "fucking",
    "shit",
    "bitch",
    "asshole",
    "pussy",
    "whore",
    "nigga",
    "nigger",
}

def is_safe(message):
    words = re.findall(r"[a-z']+", message.lower())
    return not any(word in BLOCKED_WORDS for word in words)


def filter_message(message):
    if not is_safe(message):
        return "Bad language,stop it."

    return message