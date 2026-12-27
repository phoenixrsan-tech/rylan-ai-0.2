import json
import os

FILE = "learned_words.json"

def teach_word(word, meaning):
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            words = json.load(f)
    else:
        words = {}

    words[word.lower()] = meaning

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(words, f, indent=4)

    print("AI: I learned that word!")

def explain_word(word):
    if not os.path.exists(FILE):
        return None

    with open(FILE, "r", encoding="utf-8") as f:
        words = json.load(f)

    return words.get(word.lower())