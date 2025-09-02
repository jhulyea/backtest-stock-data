import pandas as pd
import matplotlib.pyplot as plt

#load csv data
df = pd.read_csv("../data/apple_stock_data.csv", index_col=0, parse_dates=True, skiprows=[1])

#make sure numeric columns are floats
df = df.apply(pd.to_numeric, errors='coerce')

# suggestion to flatten column names if they are multi-level not single-level 
if isinstance(df.columns, pd.MultiIndex):
    df.columns = ['_'.join([str(i) for i in col if str(i) != '']) for col in df.columns]
print(df.head())

#check column names
print("Columns:", df.columns)

#plot closing price
df["Close"].plot(title="AAPL Closing Price!!!")
plt.show()