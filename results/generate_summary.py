import pandas as pd
import numpy as np
import os
from pathlib import Path

#ensures results folder
results_path = Path("../results")
results_path.mkdir(exist_ok=True)

summary_file = results_path / "summary.csv"

#metric functions
def compute_metrics(strategy_name, ticker, returns):
    """
    Compute performance metrics for a strategy.
    returns: pandas Series of daily returns
    """
    cumulative_return = (returns + 1).prod() - 1
    sharpe_ratio = (returns.mean() / returns.std()) * np.sqrt(252) if returns.std() != 0 else 0
    volatility = returns.std() * np.sqrt(252)  

    return {
        "Strategy": strategy_name,
        "Ticker": ticker,
        "Cumulative Return": round(cumulative_return, 4),
        "Sharpe Ratio": round(sharpe_ratio, 4),
        "Volatility": round(volatility, 4)
    }

#list of backtest CSV files
backtest_files = [
    ("AAPL_MA_returns.csv", "Simple MA Crossover", "AAPL"),
    ("AAPL_EMA_returns.csv", "EMA Crossover", "AAPL"),
    ("AAPL_meanreversion_returns.csv", "Mean Reversion", "AAPL"),
    ("GLD_MA_returns.csv", "Simple MA Crossover", "GLD"),
    ("GLD_EMA_returns.csv", "EMA Crossover", "GLD"),
    ("GLD_meanreversion_returns.csv", "Mean Reversion", "GLD")
]

#to read each file and compute metrics
results = []

for file_path, strategy_name, ticker in backtest_files:
    file_path = Path(__file__).parent / file_path
    if not file_path.exists():
        print(f"Warning: {file_path} does not exist. Skipping.")
        continue
    
    df = pd.read_csv(file_path, index_col=0, parse_dates=True)
    if "Strategy Return" not in df.columns:
        print(f"Warning: 'Strategy Return' not found in {file_path}. Skipping.")
        continue
    
    returns = df["Strategy Return"].dropna()
    metrics = compute_metrics(strategy_name, ticker, returns)
    results.append(metrics)

#save summary CSV
summary_df = pd.DataFrame(results)
summary_df.to_csv(summary_file, index=False)

print(f"Summary file saved to {summary_file}")
print(summary_df)
