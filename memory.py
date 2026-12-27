
import json
import os
import re

MEMORY_FILE = "memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
            return json.loads(content) if content else []
    except json.JSONDecodeError:
        print("AI: Memory file has invalid JSON.")
        return []


def teach(question, answer):
    memory = load_memory()

    memory.append({
        "question": question,
        "answer": answer
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)

    print("AI: I've saved what you taught me!")


def words(text):
    return set(re.findall(r"[a-z0-9']+", text.lower()))


def search_memory(question):
    memory = load_memory()
    question_words = words(question)

    best_answer = None
    best_score = 0

    for fact in memory:
        saved_words = words(fact["question"])

        if not saved_words:
            continue

        score = len(question_words & saved_words) / len(question_words | saved_words)

        if score > best_score:
            best_score = score
            best_answer = fact["answer"]

    if best_score >= 0.25:
        return best_answer

    return None
