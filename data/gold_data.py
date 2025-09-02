import yfinance as yf
import pandas as pd
import os

#choosing gold(traditional and oscillates) stock data and timeframe
ticker = "GLD"
start_date = "2020-01-01" #note that this includes COVID period 
end_date = "2024-12-31" #comparing the same time frame with APPL

#to download data
data = yf.download(ticker, start=start_date, end=end_date)

#this is to make sure the data folder exists
os.makedirs("../data", exist_ok=True)

#saving data to csv
csv_path = f"../data/GLD_stock_data.csv" #define csv path first
data.to_csv(csv_path)

print(f"Data downloaded and saved to ../data/GLD_stock_data.csv")