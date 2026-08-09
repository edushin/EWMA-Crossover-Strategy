import pandas as pd

from data import load_data

from strategy import (
    calculate_ewma,
    generate_signals,
    calculate_strategy_returns,
    calculate_equity_curves,
    calculate_metrics
)

from plots import (
    plot_signals,
    plot_equity
)


# Strategy parameters

ticker = "AAPL"

start_date = "2016-01-01"
end_date = "2026-01-01"

fast_span = 20
slow_span = 260

transaction_cost = 0.001


# Load market data

df = load_data(
    ticker,
    start_date,
    end_date
)



# Calculate EWMA indicators

df = calculate_ewma(
    df,
    fast_span,
    slow_span
)



# Generate trading signals

df = generate_signals(
    df
)



# Backtest strategy

df = calculate_strategy_returns(
    df,
    transaction_cost
)


# Calculate equity curves

df = calculate_equity_curves(
    df
)


# Performance stats

strategy_metrics = (
    calculate_metrics(
        df["Strategy_return_net"]
    )
)

buy_hold_metrics = (
    calculate_metrics(
        df["Stock_return"]
    )
)


results = pd.DataFrame({

    "EWMA Strategy":
        strategy_metrics,

    "Buy and Hold":
        buy_hold_metrics

})


print(results)



# Visualisations

plot_signals(
    df,
    ticker,
    fast_span,
    slow_span
)


plot_equity(
    df,
    ticker
)