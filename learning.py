
import json
import os
import re
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "patterns.json")


def load_patterns():
    if not os.path.exists(FILE):
        return {"words": {}, "pairs": {}, "triples": {}}

    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            data.setdefault("words", {})
            data.setdefault("pairs", {})
            data.setdefault("triples", {})
            return data
    except (json.JSONDecodeError, OSError):
        return {"words": {}, "pairs": {}, "triples": {}}


def learn_sentence(sentence):
    tokens = re.findall(r"[a-z']+", sentence.lower())

    if len(tokens) < 2:
        return

    data = load_patterns()
    words = data["words"]
    pairs = data["pairs"]
    triples = data["triples"]

    for word in tokens:
        words[word] = words.get(word, 0) + 1

    for first, second in zip(tokens, tokens[1:]):
        key = first + "|" + second
        pairs[key] = pairs.get(key, 0) + 1

    for first, second, third in zip(
        tokens, tokens[1:], tokens[2:]
    ):
        key = first + "|" + second + "|" + third
        triples[key] = triples.get(key, 0) + 1

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def get_vocabulary():
    return load_patterns().get("words", {})


def generate_sentence(start_word=None, max_words=12):
    data = load_patterns()
    pairs = data.get("pairs", {})
    triples = data.get("triples", {})

    if not pairs:
        return "I need to learn more before I can create sentences."

    connections = {}

    for key, count in pairs.items():
        first, second = key.split("|", 1)
        connections.setdefault(first, []).extend(
            [second] * min(count, 5)
        )

    triple_connections = {}

    for key, count in triples.items():
        first, second, third = key.split("|", 2)
        triple_connections.setdefault(
            (first, second), []
        ).extend([third] * min(count, 5))

    tokens = re.findall(r"[a-z']+", (start_word or "").lower())
    starts = [word for word in tokens if word in connections]

    word = starts[0] if starts else random.choice(list(connections))
    sentence = [word]

    for _ in range(max_words - 1):
        if len(sentence) >= 2:
            key = (sentence[-2], sentence[-1])
            choices = triple_connections.get(key, [])
        else:
            choices = []

        if not choices:
            choices = connections.get(sentence[-1], [])

        if not choices:
            break

        recent = sentence[-3:]
        better_choices = [
            choice for choice in choices
            if choice not in recent
        ]

        if better_choices:
            choices = better_choices

        sentence.append(random.choice(choices))

    return " ".join(sentence).capitalize() + "."
