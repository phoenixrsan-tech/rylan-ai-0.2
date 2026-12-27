
from memory import teach, search_memory
from knowledge import teach_word, explain_word

print("My AI is online!")
print("Commands: /teach, /word, /exit")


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

    return "I don't know that yet. You can teach me!"


while True:
    message = input("\nYou: ").strip()

    if message.lower() == "/exit":
        print("AI: Goodbye!")
        break

    elif message.lower() == "/teach":
        question = input("Question or topic: ").strip()
        answer = input("What should I learn? ").strip()

        if question and answer:
            teach(question, answer)

    elif message.lower() == "/word":
        word = input("What word should I learn? ").strip()
        meaning = input("What does it mean? ").strip()

        if word and meaning:
            teach_word(word, meaning)

    elif message:
        print("AI:", respond(message))

