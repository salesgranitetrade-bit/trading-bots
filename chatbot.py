#!/usr/bin/env python
"""Simple rule-based chatbot example in English"""

import random

RESPONSES = {
    "hello": ["Hello!", "Hi there!", "Hey!"],
    "how are you": ["I'm good, thanks!", "Doing great!", "All good here!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"],
    "black": ["Respect always. We are all equal.", "Proud and respectful.", "Diversity is strength."],
    "default": ["Sorry, I didn't understand that.", "Can you rephrase that?"]
}


def add_response(trigger: str, answer: str) -> None:
    normalized_trigger = trigger.strip().lower()
    if not normalized_trigger:
        return
    RESPONSES.setdefault(normalized_trigger, []).append(answer.strip() or "...")


def get_response(user_input: str) -> str:
    normalized = user_input.strip().lower()
    for key in RESPONSES:
        if key != "default" and key in normalized:
            return random.choice(RESPONSES[key])
    return random.choice(RESPONSES["default"])


def main() -> None:
    print("Simple Python bot (type 'quit' or 'exit' to stop, 'add' to teach me)")
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue

        lower_input = user_input.lower()

        if lower_input in {"quit", "exit", "q"}:
            print("Bot: Goodbye!")
            break

        if lower_input == "add":
            trigger = input("New trigger phrase: ").strip()
            response = input("Bot response for that trigger: ").strip()

            if not trigger or not response:
                print("Bot: Both trigger and response are required.")
                continue

            add_response(trigger, response)
            print(f"Bot: I learned how to respond to '{trigger}'.")
            continue

        answer = get_response(user_input)
        print(f"Bot: {answer}")


if __name__ == "__main__":
    main()
