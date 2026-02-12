# chatbot_nlp.py
import random
import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLTK data (run once)
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

# Initialize tools
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# ─── Define Intents ───
intents = {
    "greeting": {
        "patterns": [
            r"\b(hi|hello|hey|greetings|sup|yo)\b",
            r"what.?s up",
            r"howdy"
        ],
        "responses": [
            "Hey there! 👋 How can I help?",
            "Hello! Ready to chat? 😄",
            "Hi hi! What's on your mind?"
        ]
    },
    "goodbye": {
        "patterns": [
            r"\b(bye|goodbye|see you|cya|quit|exit)\b",
            r"talk later"
        ],
        "responses": [
            "Bye bye! 👀 Come back soon!",
            "See you later alligator! 🐊",
            "Take care! 😊"
        ]
    },
    "thanks": {
        "patterns": [
            r"\b(thanks|thank you|thx|ty)\b",
            r"appreciate it"
        ],
        "responses": [
            "You're very welcome! 😊",
            "Anytime! Glad I could help.",
            "No problem at all!"
        ]
    },
    "name": {
        "patterns": [
            r"what.?s your name",
            r"who are you",
            r"your name"
        ],
        "responses": [
            "I'm Grok-inspired bot — call me Echo! 👀",
            "Echo here, nice to meet you!",
            "Just your friendly neighborhood chatbot 😄"
        ]
    },
    "how_are_you": {
        "patterns": [
            r"how are you",
            r"how.?s it going",
            r"you good"
        ],
        "responses": [
            "I'm just chilling in the cloud — how about you?",
            "Doing great, thanks for asking! You?",
            "Fantastic — powered by Python & vibes 😎"
        ]
    },
    "unknown": {
        "responses": [
            "Hmm... not sure I got that. Can you rephrase?",
            "My brain cells are buffering... try again?",
            "Sorry, lost in translation 😅 What do you mean?"
        ]
    }
}

# Simple memory (last intent)
last_intent = None


def preprocess(text):
    # Lowercase + tokenize + remove punctuation/stopwords + lemmatize
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [lemmatizer.lemmatize(word) for word in tokens
              if word.isalnum() and word not in stop_words]
    return " ".join(tokens)


def detect_intent(user_input):
    global last_intent

    processed = preprocess(user_input)

    for intent, data in intents.items():
        if intent == "unknown":
            continue
        for pattern in data.get("patterns", []):
            if re.search(pattern, processed) or re.search(pattern, user_input.lower()):
                last_intent = intent
                return intent

    # Fallback: use context from previous intent if available
    if last_intent and random.random() < 0.3:  # 30% chance to reference context
        return last_intent

    return "unknown"


def get_response(intent):
    responses = intents.get(intent, intents["unknown"])
    return random.choice(responses["responses"])


# ─── Main Chat Loop ───
def run_chatbot():
    print("Chatbot: Hi! I'm your NLP-powered friend. Type 'quit' to exit 👀")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "bye", "goodbye"]:
            print("Chatbot: See you next time! 👋")
            break

        if not user_input:
            continue

        intent = detect_intent(user_input)
        response = get_response(intent)

        print(f"Chatbot: {response}  (intent: {intent})")


if __name__ == "__main__":
    run_chatbot()