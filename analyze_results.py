import re

with open('trading_bot_results.txt', 'r') as f:
    lines = f.readlines()

returns = []
for line in lines:
    if 'Total Return:' in line:
        match = re.search(r'([-+]?\d+\.\d+)%', line)
        if match:
            returns.append(float(match.group(1)))

if returns:
    profit_count = sum(1 for r in returns if r > 0)
    loss_count = sum(1 for r in returns if r < 0)
    avg_return = sum(returns) / len(returns)
    total_return = sum(returns)
    max_return = max(returns)
    min_return = min(returns)
    
    print("50-RUN ANALYSIS")
    print("=" * 40)
    print(f"Profitable Runs: {profit_count}/50 ({profit_count/50*100:.1f}%)")
    print(f"Loss Runs: {loss_count}/50")
    print("=" * 40)
    print(f"Average Return: {avg_return:+.2f}%")
    print(f"Total Return: {total_return:+.2f}%")
    print(f"Best Run: {max_return:+.2f}%")
    print(f"Worst Run: {min_return:+.2f}%")
    print("=" * 40)
