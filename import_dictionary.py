
import json
import os
import nltk
from nltk.corpus import wordnet as wn

FILE = "learned_words.json"

print("Loading WordNet dictionary...")

# Check that WordNet is installed
try:
    wn.ensure_loaded()
except LookupError:
    print("WordNet is missing. Downloading it...")
    nltk.download("wordnet")
    wn.ensure_loaded()

# Load existing knowledge
if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as f:
        words = json.load(f)
else:
    words = {}

new_words = 0

# Import every WordNet word
for word in wn.all_lemma_names():

    meanings = []

    for synset in wn.synsets(word):
        definition = synset.definition()
        part = synset.pos()

        entry = f"[{part}] {definition}"

        if entry not in meanings:
            meanings.append(entry)

    clean_word = word.lower().replace("_", " ")

    if meanings and clean_word not in words:
        words[clean_word] = "\n".join(meanings)
        new_words += 1

# Save dictionary
with open(FILE, "w", encoding="utf-8") as f:
    json.dump(words, f, indent=2, ensure_ascii=False)

print("\nDICTIONARY IMPORT COMPLETE!")
print("New words imported:", new_words)
print("Total words stored:", len(words))
print("Saved to:", FILE)
