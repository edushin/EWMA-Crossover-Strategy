# EWMA Crossover Trading Strategy

A Python implementation and backtest of an Exponentially Weighted Moving Average (EWMA) crossover trading strategy.

The project downloads historical market data using `yfinance`, generates long/cash trading signals based on fast and slow EWMAs, accounts for transaction costs, and compares the strategy against a buy-and-hold benchmark.

## Strategy Logic

The strategy uses two exponentially weighted moving averages:

- **Fast EWMA:** reacts more quickly to recent price movements
- **Slow EWMA:** captures the longer-term trend

Trading rules:

- Fast EWMA > Slow EWMA → Long position
- Fast EWMA <= Slow EWMA → Hold cash

A buy signal is generated when the position changes from 0 to 1.

A sell signal is generated when the position changes from 1 to 0.

## Project Structure

```text
EWMA-Crossover/
├── main.py
├── data.py
├── strategy.py
├── plots.py
├── README.md
└── requirements.txt
```

### `data.py`

Downloads historical OHLCV data and performs basic cleaning and validation.

### `strategy.py`

Contains the main strategy logic:

- EWMA calculation
- Trading signal generation
- Daily strategy returns
- Transaction costs
- Equity curves
- Performance metrics

### `plots.py`

Contains functions for:

- Plotting price, EWMA indicators, and trading signals
- Plotting strategy performance against buy-and-hold

### `main.py`

Defines the strategy parameters and runs the complete backtest pipeline.

## Methodology

The strategy is evaluated using daily historical price data.

Daily stock returns are calculated as:

```python
df["Stock_return"] = df["Close"].pct_change()
```

The strategy return uses the previous day's position:

```python
df["Strategy_return"] = (
    df["Position"].shift(1)
    * df["Stock_return"]
)
```

The one-period shift prevents the strategy from using information from the same period in which the return is earned.

Transaction costs are applied whenever the portfolio position changes:

```python
df["Turnover"] = (
    df["Position"]
    .diff()
    .abs()
    .fillna(0)
)
```

Net strategy returns are then calculated as:

```python
df["Strategy_return_net"] = (
    df["Strategy_return"]
    - df["Trading_cost"]
)
```

## Performance Metrics

The strategy is evaluated using:

- Total return
- Annualised return
- Annualised volatility
- Sharpe ratio
- Maximum drawdown

Performance is compared against a passive buy-and-hold investment in the same asset.

## Equity Curves

Both strategies are normalised to an initial portfolio value of 1.

The buy-and-hold equity curve represents continuous investment in the underlying asset.

The EWMA strategy equity curve represents the compounded value of the portfolio while following the long/cash EWMA trading rule.

## Example Parameters

The current implementation allows the following parameters to be changed in `main.py`:

```python
ticker = "AAPL"

start_date = "2016-01-01"
end_date = "2026-01-01"

fast_span = 20
slow_span = 260

transaction_cost = 0.001
```

The same strategy can therefore be tested on different assets and with different EWMA configurations.

## Requirements

Install the required packages with:

```bash
pip install -r requirements.txt
```

Required libraries:

- pandas
- NumPy
- yfinance
- Matplotlib

## Running the Project

Run:

```bash
python main.py
```

The script will:

1. Download historical market data.
2. Calculate the fast and slow EWMAs.
3. Generate trading signals.
4. Backtest the strategy.
5. Calculate performance statistics.
6. Plot the EWMA crossover signals.
7. Plot strategy performance against buy-and-hold.

## Limitations

This is a simplified backtest intended for educational and quantitative research purposes.

Current limitations include:

- Fixed EWMA parameters
- Simplified transaction costs
- No slippage
- No bid-ask spread modelling
- No interest earned on cash
- No out-of-sample parameter optimisation
- No position sizing or volatility targeting
- Results may be sensitive to the selected asset and EWMA parameters

The strategy is therefore not intended to represent a production-ready trading system.

## Possible Extensions

Future improvements could include:

- Train/test or in-sample/out-of-sample evaluation
- EWMA parameter optimisation
- Parameter sensitivity analysis
- Testing across multiple assets
- Comparison with SMA crossover strategies
- Volatility targeting
- Long/short implementation
- More realistic transaction cost modelling
- Benchmarking risk-adjusted performance across different market regimes

## Data Source

Historical price data is downloaded using the `yfinance` Python package:

https://github.com/ranaroussi/yfinance

`yfinance` provides access to historical market data sourced from Yahoo Finance.

## Disclaimer

This project is for educational and research purposes only and does not constitute financial or investment advice.
