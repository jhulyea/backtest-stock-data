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

#calculate EMAs
df['EMA20'] = df['Close'].ewm(span=20, adjust=False).mean()
df['EMA100'] = df['Close'].ewm(span=100, adjust=False).mean()

#generate buy/sell signals
df['Signal'] = 0
df['Signal'] = (df['EMA20'] > df['EMA100']).astype(int)
df['Position'] = df['Signal'].diff() #1 means buy, -1 means sell

#track strategy returns
df['Daily Return'] = df['Close'].pct_change() #calculates percentage change from previous row -- daily returns
df['Strategy Return'] = df['Signal'].shift(1) * df['Daily Return'] 
#this multiplication calculates daily profit/loss
#shift(1) shifts signals down by one day so you only act the next day after the signal is generated -- prevents look-ahead bias.

#plot closing price and EMAs
plt.figure(figsize=(14,7))
plt.plot(df['Close'], label='Close')
plt.plot(df['EMA20'], label='EMA20')
plt.plot(df['EMA100'], label='EMA100')
plt.scatter(df.index[df['Position']==1], df['Close'][df['Position']==1], marker='^', color='g', label='Buy')
plt.scatter(df.index[df['Position']==-1], df['Close'][df['Position']==-1], marker='v', color='r', label='Sell')
plt.title("AAPL EMA Crossover Strategy")
plt.legend()

results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)
plt.savefig(results_path / "APPL_EMA.png", dpi=300)

plt.show()

#print results
cumulative_return = (1 + df['Strategy Return']).cumprod()[-1] - 1
print(f"Strategy cumulative return: {cumulative_return:.2%}") #round to 2dp

cumulative_buyhold = (1 + df['Daily Return']).cumprod()
print(f"Buy-and-hold cumulative return: {cumulative_buyhold[-1]-1:.2%}")

#strategy cumulative return was 96.82% in that period. 
#buy and hold cumulative return was 246.45%. 
#so in this case, buy and hold outperformed the EMA crossover strategy.

import os
from pathlib import Path

#ensure results folder inside project
results_path = Path(__file__).parent.parent / "results"
results_path.mkdir(exist_ok=True)

#save CSV
csv_file = results_path / "AAPL_EMA_returns.csv"
df[['Strategy Return', 'Daily Return']].to_csv(csv_file, index=True)
print(f"CSV saved to {csv_file}")
