# ============================================================
# AI BASED CUSTOMER SUPPORT CHATBOT
# FIXED VERSION (TYPE MESSAGE LOOP PROBLEM SOLVED)
# Language : Python
# Author   : Student Project
# ============================================================

import time
import random
import json
import os
import datetime

# ============================================================
# GLOBAL VARIABLES
# ============================================================

BOT_NAME = "AI Support Bot"
DATA_FILE = "chatbot_memory.json"
CHAT_LOG = "chat_history.txt"

# ============================================================
# LOAD / SAVE MEMORY
# ============================================================

def load_memory():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    else:
        return {}

def save_memory(memory):
    with open(DATA_FILE, "w") as file:
        json.dump(memory, file, indent=4)

memory = load_memory()

# ============================================================
# CHAT LOGGING
# ============================================================

def log_chat(user, bot):
    with open(CHAT_LOG, "a") as file:
        file.write(f"User: {user}\n")
        file.write(f"Bot: {bot}\n")
        file.write("-" * 40 + "\n")

# ============================================================
# BASIC NLP CLEANING
# ============================================================

def clean_text(text):
    text = text.lower()
    symbols = "!@#$%^&*()_+=-{}[]|:;\"'<>,.?/"
    for s in symbols:
        text = text.replace(s, "")
    return text

# ============================================================
# RESPONSE DATABASE
# ============================================================

responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi! Welcome to customer support",
        "Greetings! How may I assist you?"
    ],
    "price": [
        "Please check our website for pricing details.",
        "Our pricing depends on the selected plan."
    ],
    "problem": [
        "Sorry for the inconvenience. Please explain your issue.",
        "We regret the issue. Can you describe the problem?"
    ],
    "contact": [
        "You can contact support at support@email.com",
        "Customer care number: 1800-123-456"
    ],
    "thanks": [
        "You're welcome 😊",
        "Happy to help!"
    ],
    "bye": [
        "Thank you for contacting support. Bye!",
        "Have a great day!"
    ]
}

# ============================================================
# INTENT DETECTION
# ============================================================

def detect_intent(text):
    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"
    if any(word in text for word in ["price", "cost", "rate"]):
        return "price"
    if any(word in text for word in ["problem", "issue", "error"]):
        return "problem"
    if any(word in text for word in ["contact", "call", "number"]):
        return "contact"
    if any(word in text for word in ["thanks", "thank you"]):
        return "thanks"
    if any(word in text for word in ["bye", "exit", "quit"]):
        return "bye"
    return "unknown"

# ============================================================
# AI RESPONSE GENERATOR
# ============================================================

def generate_response(intent, user_text):
    if intent in responses:
        reply = random.choice(responses[intent])
    else:
        reply = learn_response(user_text)
    return reply

# ============================================================
# LEARNING FUNCTION (AI BEHAVIOR)
# ============================================================

def learn_response(user_text):
    if user_text in memory:
        return memory[user_text]

    print("Bot: I don't know this question 🤖")
    print("Bot: Can you teach me the correct answer?")
    new_answer = input("Teach me: ")

    memory[user_text] = new_answer
    save_memory(memory)

    return "Thank you! I have learned this 👍"

# ============================================================
# USER MENU
# ============================================================

def show_menu():
    print("\n========= CUSTOMER SUPPORT MENU =========")
    print("1. Product Price")
    print("2. Technical Problem")
    print("3. Contact Support")
    print("4. Exit")
    print("========================================")

# ============================================================
# MENU HANDLER
# ============================================================

def handle_menu(choice):
    if choice == "1":
        return random.choice(responses["price"])
    elif choice == "2":
        return random.choice(responses["problem"])
    elif choice == "3":
        return random.choice(responses["contact"])
    elif choice == "4":
        return random.choice(responses["bye"])
    else:
        return "Invalid option. Please try again."

# ============================================================
# MAIN CHATBOT FUNCTION
# ============================================================

def chatbot():
    print("=" * 50)
    print(f"🤖 {BOT_NAME}")
    print("AI-Based Customer Support System")
    print("=" * 50)

    while True:  # Outer loop for input method
        print("\nChoose input method:")
        print("1. Type message")
        print("2. Menu")
        method = input("Enter choice: ")

        if method == "1":
            # Type Message Mode Sub-loop
            while True:
                user_input = input("You: ")
                cleaned = clean_text(user_input)
                intent = detect_intent(cleaned)
                bot_reply = generate_response(intent, cleaned)
                print("Bot:", bot_reply)
                log_chat(user_input, bot_reply)

                if intent == "bye":
                    break  # exit Type Message mode

        elif method == "2":
            # Menu Mode Sub-loop
            while True:
                show_menu()
                choice = input("Select option: ")
                bot_reply = handle_menu(choice)
                print("Bot:", bot_reply)
                log_chat(choice, bot_reply)

                if choice == "4":
                    return  # Exit program
                # Ask user again if wants to continue menu
                continue_menu = input("Do you want to continue Menu? (yes/no): ").lower()
                if continue_menu != "yes":
                    break

        else:
            print("Invalid choice. Please try again.")

# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    chatbot()

# ============================================================
# END OF PROGRAM
# ============================================================