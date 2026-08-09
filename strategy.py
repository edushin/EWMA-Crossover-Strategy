import pandas as pd
import numpy as np


def calculate_ewma(
    df,
    fast_span,
    slow_span
):

    df = df.copy()

    df["EWMA_fast"] = (
        df["Close"]
        .ewm(
            span=fast_span,
            adjust=False
        )
        .mean()
    )

    df["EWMA_slow"] = (
        df["Close"]
        .ewm(
            span=slow_span,
            adjust=False
        )
        .mean()
    )

    return df


def generate_signals(df):

    df = df.copy()

    # Long / cash strategy
    df["Position"] = np.where(
        df["EWMA_fast"] > df["EWMA_slow"],
        1,
        0
    )

    # Detect position changes
    df["Trade"] = (
        df["Position"]
        .diff()
        .fillna(0)
    )

    return df


def calculate_strategy_returns(
    df,
    transaction_cost
):

    df = df.copy()

    # Daily stock return
    df["Stock_return"] = (
        df["Close"]
        .pct_change()
    )

    # Use yesterday's position
    # to avoid look-ahead bias
    df["Strategy_return"] = (
        df["Position"].shift(1)
        * df["Stock_return"]
    )

    # Measure how much the position changed
    df["Turnover"] = (
        df["Position"]
        .diff()
        .abs()
        .fillna(0)
    )

    # Trading costs
    df["Trading_cost"] = (
        df["Turnover"]
        * transaction_cost
    )

    # Net strategy returns
    df["Strategy_return_net"] = (
        df["Strategy_return"]
        - df["Trading_cost"]
    )

    return df


def calculate_equity_curves(df):

    df = df.copy()

    # Buy and hold
    df["Buy_hold_equity"] = (
        1 + df["Stock_return"].fillna(0)
    ).cumprod()

    # EWMA strategy
    df["Strategy_equity"] = (
        1 + df["Strategy_return_net"].fillna(0)
    ).cumprod()

    return df


def calculate_metrics(
    returns: pd.Series,
    periods_per_year: int = 252
) -> pd.Series:

    returns = returns.dropna()

    if returns.empty:
        raise ValueError(
            "The returns series is empty."
        )

    equity = (
        1 + returns
    ).cumprod()

    # Total return
    total_return = (
        equity.iloc[-1] - 1
    )

    # Annualised return
    annualised_return = (
        equity.iloc[-1]
        ** (
            periods_per_year
            / len(returns)
        )
        - 1
    )

    # Annualised volatility
    annualised_volatility = (
        returns.std()
        * np.sqrt(periods_per_year)
    )

    # Sharpe ratio
    if returns.std() != 0:

        sharpe_ratio = (
            returns.mean()
            / returns.std()
            * np.sqrt(periods_per_year)
        )

    else:
        sharpe_ratio = np.nan

    # Maximum drawdown
    running_max = equity.cummax()

    drawdown = (
        equity
        / running_max
        - 1
    )

    maximum_drawdown = (
        drawdown.min()
    )

    return pd.Series({
        "Total return":
            total_return,

        "Annualised return":
            annualised_return,

        "Annualised volatility":
            annualised_volatility,

        "Sharpe ratio":
            sharpe_ratio,

        "Maximum drawdown":
            maximum_drawdown
    })