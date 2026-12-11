import json
import os

FALLBACK = "Sorry, I don't have an answer to that yet. Please contact the shop directly."

STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "were", "be", "have", "has",
    "do", "does", "did", "can", "could", "would", "will", "please",
    "i", "me", "my", "we", "our", "you", "your",
    "what", "when", "where", "who", "which", "how", "much", "many",
    "to", "of", "for", "in", "on", "at", "with", "and", "or", "it",
    "this", "that", "there", "about", "any", "some", "something",
}

# Different words that mean the same thing are changed to one word.
SYNONYMS = {
    "shipping": "delivery", "ship": "delivery", "shipped": "delivery",
    "deliver": "delivery", "delivered": "delivery",
    "open": "opening", "opens": "opening",
    "hour": "hours",
    "refund": "return", "returns": "return", "returning": "return",
    "paying": "pay", "payment": "pay", "payments": "pay",
}

def tokenize(text):
    cleaned = ""
    for char in text.lower():
        if char.isalnum():
            cleaned = cleaned + char
        else:
            cleaned = cleaned + " "

    words = []
    for word in cleaned.split():
        if word in STOP_WORDS:
            continue
        words.append(SYNONYMS.get(word, word))
    return words

def load_faqs(filename):
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def count_shared_words(user_words, faq_question):
    return len(set(user_words) & set(tokenize(faq_question)))

def find_best_answer(question, faqs, min_score=1):
    words = tokenize(question)
    if len(words) == 0:
        return None

    best = None
    best_score = 0
    for faq in faqs:
        score = count_shared_words(words, faq["question"])
        if score > best_score:
            best = faq
            best_score = score

    if best is None or best_score < min_score:
        return None
    return best

def answer_question(question, faqs):
    match = find_best_answer(question, faqs)
    if match is None:
        return FALLBACK
    return match["answer"]

def main():
    faqs = load_faqs("faqs.json")
    if len(faqs) == 0:
        print("No FAQs found. Make sure faqs.json is in this folder.")
        return
    print("FAQ Chatbot. Type 'quit' to leave.")
    while True:
        question = input("You: ").strip()
        if question.lower() == "quit":
            print("Bot: Goodbye.")
            break
        print("Bot: " + answer_question(question, faqs))

if __name__ == "__main__":
    main()