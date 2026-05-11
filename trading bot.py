#!/usr/bin/env python
"""Simple rule-based chatbot example in bot.py

Run:
    python bot.py
"""

import random

RESPONSES = {
    "olá": ["Olá!", "Oi, tudo bem?", "Saudações!"],
    "como você está": ["Estou bem, obrigado!", "Tudo ótimo por aqui!"],
    "tchau": ["Tchau!", "Até logo!", "Até mais!"] ,
    "negro": ["Somos todos irmãos, respeito sempre.", "Negro com orgulho e respeito.", "A diversidade é nossa força."] ,
    "default": ["Desculpe, não entendi.", "Pode reformular?"]
}


def add_response(trigger: str, answer: str) -> None:
    """Add a new trigger/response mapping in memory."""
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
            print("Bot: Bye!")
            break
        if lower_input == "add":
            trigger = input("New trigger phrase: ").strip()
            response = input("Bot response for that trigger: ").strip()
            if not trigger or not response:
                print("Bot: Both trigger and response are required to add.")
                continue
            add_response(trigger, response)
            print(f"Bot: Great! I learned how to respond to '{trigger}'.")
            continue
        answer = get_response(user_input)
        print(f"Bot: {answer}")


if __name__ == "__main__":
    main()
import random

# Starting money
bankroll = 1000
trade_size_percent = 0.02  # 2% per trade

# Stats
wins = 0
losses = 0
trades = 0

def simulate_market():
    # "True" probability (hidden reality)
    true_prob = random.uniform(0.3, 0.7)

    # Market price (slightly wrong)
    market_prob = true_prob + random.uniform(-0.1, 0.1)

    # Clamp between 0 and 1
    market_prob = max(0.01, min(0.99, market_prob))

    return true_prob, market_prob

def run_bot(rounds=1000):
    global bankroll, wins, losses, trades

    for _ in range(rounds):
        true_prob, market_prob = simulate_market()

        # Your model (slightly better than market)
        my_prob = true_prob + random.uniform(-0.03, 0.03)

        edge = my_prob - market_prob

        if edge > 0.07:  # Only trade if 7% edge
            trades += 1
            trade_size = bankroll * trade_size_percent

            # Simulate outcome
            outcome = random.random() < true_prob

            if outcome:
                # Win
                profit = trade_size * (1 - market_prob)
                bankroll += profit
                wins += 1
            else:
                # Lose
                bankroll -= trade_size
                losses += 1

    print("Final Bankroll:", round(bankroll, 2))
    print("Trades:", trades)
    print("Wins:", wins)
    print("Losses:", losses)

run_bot()
pip install requests pandas
python -m pip install requests pandas
import random

bankroll = 1000
trade_size_percent = 0.02

wins = 0
losses = 0
trades = 0

def simulate_market():
    true_prob = random.uniform(0.3, 0.7)
    market_prob = true_prob + random.uniform(-0.1, 0.1)
    market_prob = max(0.01, min(0.99, market_prob))
    return true_prob, market_prob

def run_bot(rounds=1000):
    global bankroll, wins, losses, trades

    for _ in range(rounds):
        true_prob, market_prob = simulate_market()
        my_prob = true_prob + random.uniform(-0.03, 0.03)

        edge = my_prob - market_prob

        if edge > 0.07:
            trades += 1
            trade_size = bankroll * trade_size_percent

            outcome = random.random() < true_prob

            if outcome:
                profit = trade_size * (1 - market_prob)
                bankroll += profit
                wins += 1
            else:
                bankroll -= trade_size
                losses += 1

    print("Final Bankroll:", round(bankroll, 2))
    print("Trades:", trades)
    print("Wins:", wins)
    print("Losses:", losses)

run_bot()
python trading_bot.py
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
    python chatbot.py
    input("Press Enter to exit...")
    

