import matplotlib.pyplot as plt


def plot_signals(
    df,
    ticker,
    fast_span,
    slow_span
):

    buy_signals = (
        df[df["Trade"] == 1]
    )

    sell_signals = (
        df[df["Trade"] == -1]
    )

    plt.figure(
        figsize=(14, 7)
    )

    # Price
    plt.plot(
        df.index,
        df["Close"],
        label="Adjusted Close",
        alpha=0.6
    )

    # Fast EWMA
    plt.plot(
        df.index,
        df["EWMA_fast"],
        label=f"{fast_span}-day EWMA"
    )

    # Slow EWMA
    plt.plot(
        df.index,
        df["EWMA_slow"],
        label=f"{slow_span}-day EWMA"
    )

    # Buy signals
    plt.scatter(
        buy_signals.index,
        buy_signals["Close"],
        marker="^",
        s=80,
        label="Buy"
    )

    # Sell signals
    plt.scatter(
        sell_signals.index,
        sell_signals["Close"],
        marker="v",
        s=80,
        label="Sell"
    )

    plt.title(
        f"{ticker}: EWMA Crossover"
    )

    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.legend()

    plt.grid()

    plt.show()


def plot_equity(
    df,
    ticker
):

    plt.figure(
        figsize=(14, 7)
    )

    # EWMA strategy
    plt.plot(
        df.index,
        df["Strategy_equity"],
        label="EWMA Strategy"
    )

    # Buy and hold
    plt.plot(
        df.index,
        df["Buy_hold_equity"],
        label="Buy and Hold"
    )

    plt.title(
        f"{ticker}: Backtest Performance"
    )

    plt.xlabel("Date")

    plt.ylabel(
        "Growth of $1"
    )

    plt.legend()

    plt.grid()

    plt.show()