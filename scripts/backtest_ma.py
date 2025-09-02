import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path

#load csv data
df = pd.read_csv(
    "../data/apple_stock_data.csv", 
    header=[0, 1],  #adjusted for multi-level headers
    index_col=0, 
    parse_dates=True
)

#flatten the multi-index columns
df.columns = df.columns.get_level_values(0)

#here's where i compute moving averages
df['MA20'] = df['Close'].rolling(20).mean()
df['MA100'] = df['Close'].rolling(100).mean()

#this is to generate buy/sell signals
df['Signal'] = 0
df['Signal'] = (df['MA20'] > df['MA100']).astype(int)
df['Position'] = df['Signal'].diff() #1 means buy, -1 means sell

#plot closing price and moving averages
plt.figure(figsize=(14,7))
plt.plot(df['Close'], label='Close')
plt.plot(df['MA20'], label='MA20')
plt.plot(df['MA100'], label='MA100')
plt.scatter(df.index[df['Position']==1], df['Close'][df['Position']==1], marker='^', color='g', label='Buy')
plt.scatter(df.index[df['Position']==-1], df['Close'][df['Position']==-1], marker='v', color='r', label='Sell')
plt.title("APPL MA Crossover Strategy")
plt.legend()

results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)
plt.savefig(results_path / "APPL_MA.png", dpi=300)

plt.show()

#daily returns
df['Daily Return'] = df['Close'].pct_change()

#strategy returns: shift signal by 1 to avoid lookahead bias
df['Strategy Return'] = df['Signal'].shift(1) * df['Daily Return']


import os
from pathlib import Path

#ensure results folder inside project
results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)

#save CSV
csv_file = results_path / "AAPL_MA_returns.csv"
df[['Strategy Return', 'Daily Return']].to_csv(csv_file, index=True)
print(f"CSV saved to {csv_file}")