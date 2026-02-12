import random
import re

# Simple memory store (temporary, per server run)
conversation_memory = {}


def detect_intent(message):
    message = message.lower()

    if re.search(r"\b(hi|hello|hey)\b", message):
        return "greeting"

    if re.search(r"\b(price|cost|how much)\b", message):
        return "pricing"

    if re.search(r"\b(delivery|shipping)\b", message):
        return "delivery"

    if re.search(r"\b(service|services|offer)\b", message):
        return "services"

    if re.search(r"\b(about)\b", message):
        return "about"
    if re.search(r"\b(location)\b", message):
        return "location"


    if re.search(r"\b(thank|thanks)\b", message):
        return "thanks"

    return "unknown"
import random

def generate_response(intent):
    responses = {
        "greeting": [
            "Hello 👋 Welcome to 103Charms! How can we assist you today?",
            "Hi there! Welcome to 103Charms. What can I help you with?",
            "Hey! 👋 Glad you're here. How can 103Charms serve you today?"
        ],

        "pricing": [
            "Our products range from $10 to $200 depending on your needs. Which product are you interested in?",
            "Pricing varies by product and features. Tell me what you're looking for and I’ll guide you 😊",
            "We offer both affordable and premium options. What solution would you like pricing for?"
        ],

        "delivery": [
            "Delivery takes 2–3 business days after confirmation.",
            "We process orders within 24 hours and ship immediately.",
            "We offer fast and reliable nationwide delivery 🚚"
        ],

        "services": [
            "We offer web development, AI solutions, ecommerce systems, and intelligent automation.",
            "Our services include professional website development and smart business automation.",
            "At 103Charms, we specialize in modern digital and AI-powered solutions."
        ],

        "location": [
            "We are based in Nairobi and Thika, Kenya 🇰🇪",
            "You can find us in Nairobi and Thika, Kenya.",
            "Our offices are located in Nairobi and Thika."
        ],

        "thanks": [
            "You're very welcome 😊",
            "Glad I could help! Let me know if you need anything else.",
            "Anytime! I'm here to assist you."
        ],

        "unknown": [
            "I'm not sure I understand. Could you rephrase that for me?",
            "I may need a little clarification. Can you explain further?",
            "I’m still learning 😊 Try asking about pricing, services, delivery, or location."
        ],
        "about": [
            "we are a TECHAIOT company which aims to solve a technological problems"
        ],
        "location":[
            "we are located on cloud 9 online virtuals"
        ]
    }

    return random.choice(responses.get(intent, responses["unknown"]))



    return random.choice(responses[intent])


def get_bot_response(message, user_id="default_user"):
    intent = detect_intent(message)

    # Store last intent in memory
    conversation_memory[user_id] = intent

    return generate_response(intent)


