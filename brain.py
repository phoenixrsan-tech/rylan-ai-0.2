
import os
import json
import numpy as np
import onnxruntime as ort

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_FILE = os.path.join(BASE_DIR, "rylan_brain.onnx")
VOCAB_FILE = os.path.join(BASE_DIR, "rylan_vocab.json")

with open(VOCAB_FILE, "r", encoding="utf-8") as f:
    word_to_id = json.load(f)

id_to_word = {int(v): k for k, v in word_to_id.items()}

session = ort.InferenceSession(
    MODEL_FILE,
    providers=["CPUExecutionProvider"]
)

def generate(prompt, max_words=10):
    words = prompt.lower().split()

    tokens = [
        word_to_id.get(word, word_to_id["<UNK>"])
        for word in words
    ]

    # The exported model currently expects exactly 3 tokens.
    tokens = tokens[-3:]

    while len(tokens) < 3:
        tokens.insert(0, word_to_id["<PAD>"])

    generated = tokens[:]

    for _ in range(max_words):
        input_tokens = np.array([generated[-3:]], dtype=np.int64)

        predictions = session.run(
            ["predictions"],
            {"tokens": input_tokens}
        )[0]

        next_id = int(np.argmax(predictions[0]))

        if next_id == word_to_id["<END>"]:
            break

        generated.append(next_id)

    result = [
        id_to_word.get(token, "")
        for token in generated
        if token > 3
    ]

    return " ".join(result)
