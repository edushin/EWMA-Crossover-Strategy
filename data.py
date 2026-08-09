import pandas as pd
import yfinance as yf


def load_data(ticker, start_date, end_date):

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date
    )

    if df.empty:
        raise ValueError(
            f"No data downloaded for {ticker}"
        )

    # yfinance may return MultiIndex columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    columns_needed = [
        "Open",
        "Close",
        "High",
        "Low",
        "Volume"
    ]

    missing_columns = [
        column
        for column in columns_needed
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df = df[columns_needed].copy()

    df = df.dropna()

    return df