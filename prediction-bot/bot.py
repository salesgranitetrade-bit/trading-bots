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

        # Fixed 5% edge model
        my_prob = true_prob + 0.05

        edge = my_prob - market_prob

        if edge > 0.02:  # Trade if 2% edge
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
