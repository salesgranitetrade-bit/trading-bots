import yfinance as yf
import matplotlib.pyplot as plt
import json
from datetime import datetime, timedelta

# ==================== REAL DATA FETCHING ====================

def get_crypto_data(symbol='BTC-USD'):
    """Fetch real crypto data"""
    try:
        print(f"📥 Fetching {symbol}...")
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period='3mo')
        prices = hist['Close'].tolist()
        return prices[-50:] if len(prices) > 50 else prices
    except Exception as e:
        print(f"❌ {symbol}: {e}")
        return None

def get_stock_data(symbol='AAPL'):
    """Fetch real stock data"""
    try:
        print(f"📥 Fetching {symbol}...")
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period='3mo')
        prices = hist['Close'].tolist()
        return prices[-50:] if len(prices) > 50 else prices
    except Exception as e:
        print(f"❌ {symbol}: {e}")
        return None

def normalize_prices(prices):
    """Normalize prices to 0-1 range"""
    if not prices or len(prices) < 2:
        return None
    
    min_p = min(prices)
    max_p = max(prices)
    
    if max_p == min_p:
        return [0.5] * len(prices)
    
    return [(p - min_p) / (max_p - min_p) for p in prices]

def get_metrics(prices, lookback=10):
    """Get volatility and trend"""
    if len(prices) < lookback:
        return 0.5, 0.0
    
    recent = prices[-lookback:]
    returns = []
    for i in range(1, len(recent)):
        if recent[i-1] != 0:
            returns.append((recent[i] - recent[i-1]) / recent[i-1])
    
    volatility = sum(abs(r) for r in returns) / len(returns) if returns else 0.01
    
    avg_recent = sum(recent[-3:]) / 3
    avg_older = sum(recent[:3]) / 3
    trend = (avg_recent - avg_older) / avg_older if avg_older != 0 else 0
    
    return min(volatility, 0.5), trend

def run_trading(prices, asset_name, edge_threshold=0.05, trade_percent=0.01):
    """Execute trades on real prices"""
    
    if not prices or len(prices) < 15:
        return None
    
    norm_prices = normalize_prices(prices)
    
    bankroll = 1000
    wins = 0
    losses = 0
    trades = 0
    history = [1000]
    
    for i in range(10, len(norm_prices)):
        vol, trend = get_metrics(norm_prices[:i], lookback=10)
        
        # Simple trading logic
        if vol > 0.02 and abs(trend) > 0.01:
            trades += 1
            trade_size = bankroll * trade_percent
            
            # Win if trending up
            if trend > 0:
                bankroll += trade_size
                wins += 1
            else:
                bankroll -= trade_size
                losses += 1
            
            history.append(bankroll)
    
    if trades == 0:
        return None
    
    return_pct = ((bankroll - 1000) / 1000 * 100)
    
    return {
        'asset': asset_name,
        'price_range': f"${min(prices):.2f} - ${max(prices):.2f}",
        'trades': trades,
        'wins': wins,
        'losses': losses,
        'bankroll': round(bankroll, 2),
        'return': round(return_pct, 2),
        'history': history
    }

# ==================== MAIN ====================

print("=" * 70)
print("🌍 REAL DATA TRADING BOT (Crypto + Stocks + Forex)")
print("=" * 70)
print("\n🔄 Fetching real market data...\n")

# Fetch data
assets = [
    ('BTC-USD', 'Bitcoin'),
    ('AAPL', 'Apple Stock'),
    ('ETH-USD', 'Ethereum'),
]

results = []

for ticker, name in assets:
    if 'USD' in ticker:
        prices = get_crypto_data(ticker)
    else:
        prices = get_stock_data(ticker)
    
    if prices and len(prices) > 15:
        result = run_trading(prices, name, edge_threshold=0.03, trade_percent=0.01)
        if result:
            results.append(result)
            print(f"✅ {name}: {result['trades']} trades, {result['return']:+.2f}% return")

print("\n" + "=" * 70)
print("📊 RESULTS SUMMARY")
print("=" * 70)

for r in results:
    print(f"\n{r['asset']}")
    print(f"  Price Range: {r['price_range']}")
    print(f"  Trades: {r['trades']} (W:{r['wins']} L:{r['losses']})")
    print(f"  Final: ${r['bankroll']} ({r['return']:+.2f}%)")

# Plot
if results:
    plt.figure(figsize=(12, 4))
    for i, r in enumerate(results, 1):
        plt.subplot(1, len(results), i)
        plt.plot(r['history'], linewidth=2, color='blue')
        plt.axhline(y=1000, color='green', linestyle='--', alpha=0.5)
        plt.title(f"{r['asset']}\n{r['return']:+.2f}%")
        plt.xlabel('Trades')
        plt.ylabel('Bankroll ($)')
        plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('real_data_trading.png', dpi=100)
    print("\n📈 Chart saved as 'real_data_trading.png'")
    # Removed plt.show() to avoid blocking

print("\n✅ Done!")
