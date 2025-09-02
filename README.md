# backtest-stock-data

## Overview
This project extracts historical stock data and experiments with different trading strategies, including:

- Simple Moving Average (SMA) crossover  
- Exponential Moving Average (EMA) crossover  
- Mean Reversion  

It computes performance metrics for these strategies and generates simple plots for visualization.

## Methodology
**Backtests were conducted on AAPL and GLD stocks (2020–2024).**  

Apple was chosen as a tech stock with an overall upward trend, while Gold (GLD) was chosen as a traditional, sideways-trending asset. This comparison allows us to study how different stock characteristics affect strategy effectiveness.  

For example, the Mean Reversion strategy on GLD had a cumulative return of -1.02% in this period. The strategy did not perform well on Gold, likely because:

- RSI 30/70 thresholds may be too extreme for subtle price swings  
- Mean reversion performs best on stocks with reliable, cyclical oscillations  
- Momentum strategies can also fail for sideways stocks  

Future improvements may include range-bound strategies for sideways-trending assets.

Daily strategy returns were computed, and performance metrics such as **Cumulative Return**, **Sharpe Ratio**, and **Volatility** were calculated.

## How to Navigate
- `scripts/` – Contains the backtesting scripts. Running them generates the plots.  
- `results/` – Contains the generated CSV metrics and PNG plots.

## Sample Output

### Performance Metrics
Example summary metrics for AAPL and GLD:

| Strategy             | Ticker | Cumulative Return | Sharpe Ratio | Volatility |
|---------------------|--------|-----------------|-------------|------------|
| Simple MA Crossover | AAPL   | 0.9682          | 0.8030      | 0.2211     |
| EMA Crossover       | AAPL   | 0.8765          | 0.6948      | 0.2354     |
| Mean Reversion      | AAPL   | 0.0253          | 0.0337      | 0.1574     |
| Simple MA Crossover | GLD    | 0.2384          | 0.6729      | 0.1171     |
| EMA Crossover       | GLD    | 0.2456          | 0.6845      | 0.1345     |
| Mean Reversion      | GLD    | -0.0102         | 0.0142      | 0.0802     |

### Plots
**AAPL SMA Crossover Strategy Plot**  
![AAPL SMA](results/AAPL_MA.png)

**GLD EMA Crossover Strategy Plot**  
![GLD EMA](results/GLD_EMA.png)