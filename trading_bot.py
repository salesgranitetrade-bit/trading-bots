import random
import matplotlib.pyplot as plt

# Starting money
initial_bankroll = 1000
bankroll = initial_bankroll
trade_size_percent = 0.02  # 2% per trade

# Stats
wins = 0
losses = 0
trades = 0
bankroll_history = [initial_bankroll]

def simulate_market():
    # "True" probability (hidden reality)
    true_prob = random.uniform(0.3, 0.7)

    # Market price (slightly wrong)
    market_prob = true_prob + random.uniform(-0.1, 0.1)

    # Clamp between 0 and 1
    market_prob = max(0.01, min(0.99, market_prob))

    return true_prob, market_prob

def run_bot(rounds=1000):
    global bankroll, wins, losses, trades, bankroll_history

    for i in range(rounds):
        true_prob, market_prob = simulate_market()

        # Smarter model - create adaptive bias
        bias = (true_prob - 0.5) * 0.5
        my_prob = true_prob + bias + random.uniform(-0.02, 0.02)

        edge = my_prob - market_prob

        if edge > 0.10:  # Trade only with 10% edge
            trades += 1
            trade_size = bankroll * trade_size_percent

            # Simulate outcome
            outcome = random.random() < true_prob

            if outcome:
                # Win - fixed payout
                bankroll += trade_size
                wins += 1
            else:
                # Lose - fixed loss
                bankroll -= trade_size
                losses += 1

            # Record bankroll after each trade
            bankroll_history.append(bankroll)

    print("Final Bankroll:", round(bankroll, 2))
    print("Trades:", trades)
    print("Wins:", wins)
    print("Losses:", losses)
    print("Win Rate:", round(100 * wins / trades, 2), "%")
    print("Total Return:", round(100 * (bankroll - initial_bankroll) / initial_bankroll, 2), "%")

def plot_performance():
    """Plot bankroll over time"""
    plt.figure(figsize=(12, 6))
    plt.plot(bankroll_history, linewidth=2, color='blue')
    plt.axhline(y=initial_bankroll, color='green', linestyle='--', label='Starting Bankroll')
    plt.xlabel('Trade Number')
    plt.ylabel('Bankroll ($)')
    plt.title('Trading Bot Performance Over Time')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('trading_performance.png')
    print("📈 Chart saved as 'trading_performance.png'")

for i in range(50):
    print(f"\n--- Run {i+1} ---")
    bankroll = 1000
    wins = losses = trades = 0
    run_bot()
plot_performance()
