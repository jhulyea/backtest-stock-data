import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path

#load csv data
df = pd.read_csv(
    "../data/GLD_stock_data.csv", 
    header=[0, 1],  #adjusted for multi-level headers
    index_col=0, 
    parse_dates=True
)

#flatten the multi-index columns
df.columns = df.columns.get_level_values(0)

#find relative strength index (RSI) first
window = 14
delta = df['Close'].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)
avg_gain = gain.rolling(window).mean()
avg_loss = loss.rolling(window).mean()
rs = avg_gain / avg_loss
df['RSI'] = 100 - (100 / (1 + rs))

#generate buy/sell signals based on RSI
df['Signal'] = 0
df['Signal'] = (df['RSI'] < 30).astype(int) - (df['RSI'] > 70).astype(int)
df['Position'] = df['Signal'].shift(1)  # use yesterday's signal

#calculate returns
df['Daily Return'] = df['Close'].pct_change()
df['Strategy Return'] = df['Position'] * df['Daily Return']

#print results
cumulative_return = (1 + df['Strategy Return']).cumprod()[-1] - 1
print(f"Strategy cumulative return: {cumulative_return:.2%}") 

#plot it
plt.figure(figsize=(14,7))
plt.plot(df['Close'], label='Close')
plt.plot(df['RSI'], label='RSI', color='orange')
plt.title("GLD Close Price & RSI")
plt.axhline(70, color='r', linestyle='--') #overbought
plt.axhline(30, color='g', linestyle='--') #oversold
plt.legend()

results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)
plt.savefig(results_path / "GLD_meanreversion.png", dpi=300)

plt.show()

#conclusion: strategy cumulative return was -1.02% in that period
#this mean reversion strat also did not perform well for a sideways stock like gold. why?
#perhaps RSI 30/70 thresholds are too extreme for gold which may have subtle swings.
#mean reversion works best for stocks with clear cyclical patterns
#the oscillations must be reliable, with enough magnitude to capture profit before reversing
#momentum strategies could also fail for gold because it's sideways
#range-bound strategies might work better for gold

import os
from pathlib import Path

#ensure results folder inside project
results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)

#save CSV
csv_file = results_path / "GLD_meanreversion_returns.csv"
df[['Strategy Return', 'Daily Return']].to_csv(csv_file, index=True)
print(f"CSV saved to {csv_file}")
