from neural_brain import generate
from flask import Flask, render_template, request, jsonify
from memory import search_memory
from knowledge import explain_word
from learning import learn_sentence, generate_sentence
from chat_filter import is_safe, filter_message

app = Flask(__name__)



def respond(message):
    answer = search_memory(message)

    if answer:
        return answer

    question = message.lower().strip()

    for prefix in ["what is ", "define ", "what does "]:
        if question.startswith(prefix):
            word = question[len(prefix):].strip()

            if word.endswith(" mean?"):
                word = word[:-6].strip()
            elif word.endswith("?"):
                word = word[:-1].strip()

            meaning = explain_word(word)

            if meaning:
                return meaning

    return generate(message)



@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please enter a message."})

    # Check incoming messages before learning
    if not is_safe(message):
        return jsonify({
            "reply": "Let's keep the conversation respectful."
        })

    learn_sentence(message)

    # Check outgoing responses too
    reply = respond(message)
    reply = filter_message(reply)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
