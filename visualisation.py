import matplotlib.pyplot as plt


def plot_signals(stock):

    buy_signals = stock[
        stock["Signal"] == 1
    ]

    sell_signals = stock[
        stock["Signal"] == -1
    ]

    plt.figure(figsize=(14,7))

    # Stock price
    plt.plot(
        stock.index,
        stock["Close"],
        label="Stock Price"
    )

    # Only show moving averages if they exist
    if "MA20" in stock.columns:
        plt.plot(
            stock.index,
            stock["MA20"],
            label="20 Day Average"
        )

    if "MA50" in stock.columns:
        plt.plot(
            stock.index,
            stock["MA50"],
            label="50 Day Average"
        )

    # Buy signals
    plt.scatter(
        buy_signals.index,
        buy_signals["Close"],
        label="BUY",
        marker="^",
        s=120
    )

    # Sell signals
    plt.scatter(
        sell_signals.index,
        sell_signals["Close"],
        label="SELL",
        marker="v",
        s=120
    )

    plt.title("Trading Signals")
    plt.xlabel("Date")
    plt.ylabel("Price (£)")
    plt.legend()
    plt.grid(True)

    plt.show()