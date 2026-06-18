def momentum_strategy(stock):

    # price movement over 5 days
    stock["Momentum"] = (
        stock["Close"].diff(5)
    )

    stock["Signal"] = 0

    # buy signal
    stock.loc[
        stock["Momentum"] > 0,
        "Signal"
    ] = 1

    # sell signal
    stock.loc[
        stock["Momentum"] < 0,
        "Signal"
    ] = -1

    # Detect signal changes
    stock["Trade"] = (
        stock["Signal"].diff()
    )

    return stock