import random

print(" Namaste! I am your Farm Help Chatbot.")
print("Ask me about crops, weather, pests, soil, or government schemes.")
print("Type 'exit' to end the chat.\n")

# Predefined responses
responses = {
    "crop": [
        "For better yield, rotate crops every season.",
        "Make sure to use certified seeds for good productivity.",
        "Which crop are you asking about specifically?"
    ],
    "pest": [
        "Use neem oil spray for organic pest control.",
        "Check for common pests like aphids and caterpillars.",
        "Keep your field clean to reduce pest attacks."
    ],
    "soil": [
        "Do soil testing every 2-3 years to maintain fertility.",
        "Add compost and organic manure to improve soil health.",
        "Which crop are you planning to grow on this soil?"
    ],
    "weather": [
        "Check IMD website or local weather apps for daily updates.",
        "Avoid irrigation if rainfall is predicted.",
        "Would you like me to suggest drought-resistant crops?"
    ],
    "scheme": [
        "You can check PM-Kisan scheme for direct income support.",
        "Crop Insurance (PMFBY) helps during losses.",
        "Many state-level subsidies are available. Contact your local agriculture office."
    ],
    "default": [
        "Sorry, I don’t understand. Could you ask in another way?",
        "I am still learning! Try asking about crops, soil, pests, weather, or schemes."
    ]
}

# Chat loop
while True:
    user_input = input(" You: ").lower()

    if user_input in ["exit", "quit", "bye"]:
        print(" Chatbot: Thank you! Wishing you a good harvest! 🌾")
        break

    found = False
    for key in responses.keys():
        if key in user_input:
            print(" Chatbot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print(" Chatbot:", random.choice(responses["default"]))
