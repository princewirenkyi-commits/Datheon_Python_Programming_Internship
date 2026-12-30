"""A support assistant that answers from a JSON file of saved questions."""
import json
import re
from pathlib import Path

FOLDER = Path(__file__).parent
FAQ_FILE = FOLDER / "faq.json"
UNKNOWN_FILE = FOLDER / "unknown_questions.txt"
MINIMUM_SCORE = 0.4
GOODBYES = {"bye", "exit", "quit"}
COMMON = {"a", "an", "the", "is", "are", "i", "my", "do", "you", "your",
          "of", "to", "what", "when", "how", "will"}


def load_data():
    """Return the greetings and the saved questions."""
    data = json.loads(FAQ_FILE.read_text(encoding="utf-8"))
    return set(data["greetings"]), data["faqs"]


def clean(text):
    """'Good Morning!!' -> 'good morning'"""
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def useful_words(text):
    """Return the words that carry meaning, as a set."""
    return set(clean(text).split()) - COMMON


def score(user_text, saved_question):
    """Return the share of the user's words found in the saved question."""
    user = useful_words(user_text)
    if not user:
        return 0
    return len(user & useful_words(saved_question)) / len(user)


def find_answer(text, faqs):
    """Return the best answer, or None if no question is close enough."""
    best = max(faqs, key=lambda faq: score(text, faq["question"]))
    if score(text, best["question"]) >= MINIMUM_SCORE:
        return best["answer"]
    return None


def save_unknown(text):
    with open(UNKNOWN_FILE, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def help_text(faqs):
    questions = [f"  - {faq['question']}" for faq in faqs]
    return "You can ask me:\n" + "\n".join(questions)


def reply(text, greetings, faqs):
    """Choose what the bot says."""
    cleaned = clean(text)
    if cleaned in greetings:
        return "Hello! How can I help you?"
    if cleaned == "help":
        return help_text(faqs)
    if not useful_words(text):
        return "Please type a question with a few more words, or type help."
    answer = find_answer(text, faqs)
    if answer is None:
        save_unknown(text)
        return "Sorry, I do not know that. Type help to see what I can answer."
    return answer


def main():
    try:
        greetings, faqs = load_data()
    except FileNotFoundError:
        print(f"Question file not found: {FAQ_FILE}")
        return
    except (json.JSONDecodeError, KeyError):
        print("faq.json is not written correctly. Check the commas and quotes.")
        return
    if not faqs:
        print("faq.json has no questions yet.")
        return

    print("Bot: Hello! Ask me a question. Type help for topics or bye to stop.")
    while True:
        text = input("You: ").strip()
        if clean(text) in GOODBYES:
            print("Bot: Goodbye!")
            break
        print("Bot:", reply(text, greetings, faqs))


if __name__ == "__main__":
    main()