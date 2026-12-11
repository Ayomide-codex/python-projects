import json
import os

# This chatbot does RETRIEVAL: it finds the best matching question in a list of FAQs
# and returns that FAQ's answer. No AI model is writing the answer.
# A RAG system does the same retrieval step, then gives the retrieved text to an LLM
# so it can write the final answer. You are building the "R" in RAG.
#
# A FAQ is a dictionary: {"question": "What are your opening hours?", "answer": "..."}

FALLBACK = "Sorry, I don't have an answer to that yet. Please contact the shop directly."

# Very common words that do not help to find the right FAQ.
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
    # TODO 1: break the text into a clean list of useful words.
    # - Make the text lowercase.
    # - Build a new string: keep letters and digits (char.isalnum()),
    #   change every other character (punctuation) into a space.
    # - Split it into words (.split()).
    # - Skip every word that is in STOP_WORDS.
    # - For the other words, add SYNONYMS.get(word, word) to a list.
    # Return the list, in the same order as the text.
    # Example: tokenize("What are your opening hours?") gives ["opening", "hours"]
    pass

def load_faqs(filename):
    # TODO 2: like load_tasks in Project 4.
    # If the file does not exist, return []. Otherwise read it with json.load.
    # If the JSON is damaged (json.JSONDecodeError), return [].
    pass

def count_shared_words(user_words, faq_question):
    # TODO 3: how many words do the two texts share?
    # Return len(set(user_words) & set(tokenize(faq_question)))
    # (& gives the words that are in BOTH sets.)
    pass

def find_best_answer(question, faqs, min_score=1):
    # TODO 4: return the FAQ dictionary that matches best, or None.
    # - words = tokenize(question). If it is empty, return None.
    # - Go through every faq and score it: count_shared_words(words, faq["question"]).
    # - Remember the faq with the highest score. If two FAQs have the same score,
    #   keep the first one (only replace when the new score is strictly higher).
    # - If nothing matched, or the best score is below min_score, return None.
    pass

def answer_question(question, faqs):
    # TODO 5: use find_best_answer. If it gives None, return FALLBACK.
    # Otherwise return the answer text of the matched FAQ.
    pass

def main():
    # TODO 6: a chat in the terminal.
    # Load faqs.json. If it is empty, print a message and stop.
    # Then loop: ask "You: ", stop when the user types quit,
    # otherwise print "Bot: " followed by answer_question(...).
    pass

if __name__ == "__main__":
    main()