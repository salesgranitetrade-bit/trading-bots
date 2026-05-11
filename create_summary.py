import re
import matplotlib.pyplot as plt
import numpy as np

# Parse all 50 runs
with open('trading_bot_smart_results.txt', 'r') as f:
    lines = f.readlines()

returns = []
trades_list = []
win_rates = []

for line in lines:
    if 'Total Return:' in line:
        match = re.search(r'([-+]?\d+\.\d+)%', line)
        if match:
            returns.append(float(match.group(1)))
    if 'Trades:' in line:
        match = re.search(r'Trades: (\d+)', line)
        if match:
            trades_list.append(int(match.group(1)))
    if 'Win Rate:' in line:
        match = re.search(r'Win Rate: ([\d.]+)%', line)
        if match:
            win_rates.append(float(match.group(1)))

# Create comprehensive visualization
fig = plt.figure(figsize=(16, 10))

# 1. Returns distribution
ax1 = plt.subplot(2, 3, 1)
ax1.hist(returns, bins=15, color='green', alpha=0.7, edgecolor='black')
ax1.axvline(np.mean(returns), color='red', linestyle='--', linewidth=2, label=f'Mean: {np.mean(returns):.2f}%')
ax1.set_xlabel('Return %')
ax1.set_ylabel('Frequency')
ax1.set_title('50-Run Returns Distribution')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. Cumulative returns
ax2 = plt.subplot(2, 3, 2)
cumulative = np.cumsum(returns)
ax2.plot(cumulative, linewidth=2, marker='o', markersize=4, color='blue')
ax2.fill_between(range(len(cumulative)), cumulative, alpha=0.3, color='blue')
ax2.set_xlabel('Run Number')
ax2.set_ylabel('Cumulative Return %')
ax2.set_title('Cumulative Returns Over 50 Runs')
ax2.grid(True, alpha=0.3)

# 3. Individual run returns
ax3 = plt.subplot(2, 3, 3)
colors = ['green' if r > 0 else 'red' for r in returns]
ax3.bar(range(1, len(returns)+1), returns, color=colors, alpha=0.7, edgecolor='black')
ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
ax3.axhline(y=np.mean(returns), color='blue', linestyle='--', linewidth=2, label='Mean')
ax3.set_xlabel('Run Number')
ax3.set_ylabel('Return %')
ax3.set_title('Individual Run Performance')
ax3.legend()
ax3.grid(True, alpha=0.3, axis='y')

# 4. Win rates
ax4 = plt.subplot(2, 3, 4)
ax4.plot(win_rates, linewidth=2, marker='s', markersize=4, color='purple')
ax4.axhline(y=50, color='red', linestyle='--', linewidth=2, label='Break-even (50%)')
ax4.axhline(y=np.mean(win_rates), color='green', linestyle='--', linewidth=2, label=f'Mean: {np.mean(win_rates):.2f}%')
ax4.set_ylim([40, 70])
ax4.set_xlabel('Run Number')
ax4.set_ylabel('Win Rate %')
ax4.set_title('Win Rates Across 50 Runs')
ax4.legend()
ax4.grid(True, alpha=0.3)

# 5. Trades vs Returns
ax5 = plt.subplot(2, 3, 5)
scatter = ax5.scatter(trades_list, returns, c=returns, cmap='RdYlGn', s=100, alpha=0.7, edgecolor='black')
ax5.set_xlabel('Number of Trades')
ax5.set_ylabel('Return %')
ax5.set_title('Trades vs Returns')
plt.colorbar(scatter, ax=ax5, label='Return %')
ax5.grid(True, alpha=0.3)

# 6. Statistics box
ax6 = plt.subplot(2, 3, 6)
ax6.axis('off')
stats_text = f"""
SMART ADAPTIVE MODEL - 50 RUN STATISTICS

Profitable Runs: {sum(1 for r in returns if r > 0)}/50 ({sum(1 for r in returns if r > 0)/50*100:.1f}%)

Average Return: {np.mean(returns):.2f}%
Total Return: {sum(returns):.2f}%
Median Return: {np.median(returns):.2f}%

Best Run: {max(returns):.2f}%
Worst Run: {min(returns):.2f}%

Standard Deviation: {np.std(returns):.2f}%
Sharpe Ratio: {np.mean(returns)/np.std(returns):.2f}

Average Win Rate: {np.mean(win_rates):.2f}%
Average Trades: {np.mean(trades_list):.0f}

Strategy: Adaptive Bias Model
- bias = (true_prob - 0.5) * 0.5
- my_prob = true_prob + bias + random(-0.02, 0.02)
- Edge threshold: 0.10
- Win/Loss ratio: 1:1 (symmetric)
"""

ax6.text(0.1, 0.5, stats_text, fontsize=10, verticalalignment='center', 
         family='monospace', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.suptitle('Trading Bot Performance Analysis - Smart Adaptive Model', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('smart_model_50_runs.png', dpi=300, bbox_inches='tight')
print("✅ Chart saved as 'smart_model_50_runs.png'")
plt.show()
