import json
import pytest
from chatbot import (FALLBACK, answer_question, count_shared_words,
                     find_best_answer, load_faqs, tokenize)
from chatbot_app import create_app

# Do not change this file. These tests check your chatbot.py.
# Run them with:  pytest -v

FAQS = [
    {"question": "What are your opening hours?", "answer": "We are open Monday to Saturday, 9am to 6pm."},
    {"question": "How long does delivery take?", "answer": "Delivery takes 2 to 5 working days."},
    {"question": "How can I pay for my order?", "answer": "You can pay by bank transfer or card."},
    {"question": "What is your return policy?", "answer": "You can return items within 7 days."},
]

# ---------- tokenize ----------

def test_tokenize_removes_stop_words_and_punctuation():
    assert tokenize("What are your opening hours?") == ["opening", "hours"]

def test_tokenize_makes_text_lowercase():
    assert tokenize("DELIVERY Time!!") == ["delivery", "time"]

def test_tokenize_changes_synonyms_to_one_word():
    assert tokenize("shipping") == ["delivery"]
    assert tokenize("Payment") == ["pay"]

def test_tokenize_of_nothing_useful_gives_an_empty_list():
    assert tokenize("") == []
    assert tokenize("the a of") == []
    assert tokenize("???") == []

# ---------- load_faqs ----------

def test_load_faqs_of_a_missing_file_gives_an_empty_list(tmp_path):
    assert load_faqs(str(tmp_path / "missing.json")) == []

def test_load_faqs_reads_a_valid_file(tmp_path):
    filename = tmp_path / "faqs.json"
    filename.write_text(json.dumps(FAQS))
    assert load_faqs(str(filename)) == FAQS

def test_load_faqs_of_a_damaged_file_gives_an_empty_list(tmp_path):
    filename = tmp_path / "faqs.json"
    filename.write_text("{ this is not json")
    assert load_faqs(str(filename)) == []

# ---------- matching ----------

def test_count_shared_words():
    assert count_shared_words(["pay", "card"], "How can I pay for my order?") == 1
    assert count_shared_words(["shoes"], "How can I pay for my order?") == 0

def test_find_best_answer_for_opening_times():
    match = find_best_answer("What time do you open?", FAQS)
    assert match["question"] == "What are your opening hours?"

def test_find_best_answer_for_delivery_uses_synonyms():
    match = find_best_answer("How much time does shipping take?", FAQS)
    assert match["question"] == "How long does delivery take?"

def test_find_best_answer_for_payment():
    match = find_best_answer("Can I pay with a card?", FAQS)
    assert match["question"] == "How can I pay for my order?"

def test_find_best_answer_for_returns():
    match = find_best_answer("Can I return something?", FAQS)
    assert match["question"] == "What is your return policy?"

def test_find_best_answer_gives_none_when_nothing_matches():
    assert find_best_answer("Do you sell shoes for children?", FAQS) is None

def test_find_best_answer_gives_none_for_an_empty_question():
    assert find_best_answer("", FAQS) is None
    assert find_best_answer("???", FAQS) is None

def test_find_best_answer_respects_min_score():
    assert find_best_answer("pay", FAQS, min_score=2) is None

def test_find_best_answer_keeps_the_first_when_scores_tie():
    match = find_best_answer("pay or return", FAQS)
    assert match["question"] == "How can I pay for my order?"

def test_answer_question_gives_the_answer_text():
    assert answer_question("When do you open?", FAQS) == "We are open Monday to Saturday, 9am to 6pm."

def test_answer_question_gives_the_fallback_when_nothing_matches():
    assert answer_question("Do you sell shoes for children?", FAQS) == FALLBACK
    assert answer_question("", FAQS) == FALLBACK

# ---------- the web API (chatbot_app.py is already finished) ----------

@pytest.fixture
def client():
    app = create_app(FAQS)
    app.config["TESTING"] = True
    return app.test_client()

def test_api_ask_returns_the_matching_answer(client):
    response = client.post("/ask", json={"question": "When do you open?"})
    assert response.status_code == 200
    assert response.get_json() == {
        "answer": "We are open Monday to Saturday, 9am to 6pm.",
        "matched_question": "What are your opening hours?",
    }

def test_api_ask_returns_the_fallback_when_nothing_matches(client):
    response = client.post("/ask", json={"question": "Do you sell shoes for children?"})
    assert response.status_code == 200
    assert response.get_json() == {"answer": FALLBACK, "matched_question": None}

def test_api_ask_without_a_question_returns_400(client):
    assert client.post("/ask", json={"question": "   "}).status_code == 400
    assert client.post("/ask", json={}).status_code == 400
    assert client.post("/ask").status_code == 400

def test_api_lists_the_questions(client):
    response = client.get("/faqs")
    assert response.status_code == 200
    assert response.get_json() == [faq["question"] for faq in FAQS]

def test_home_page_is_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.content_type