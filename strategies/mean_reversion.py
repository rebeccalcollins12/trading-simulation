def mean_reversion_strategy(stock):

    # Create 20-day moving average
    stock["Average"] = (
        stock["Close"]
        .rolling(window=20)
        .mean()
    )

    stock["Signal"] = 0

    close_prices = stock["Close"].squeeze()

    # buy when price is below average
    stock.loc[
        close_prices < (stock["Average"] * 0.99),
        "Signal"
    ] = 1

    # sell when price is above average
    stock.loc[
        close_prices > (stock["Average"] * 1.01),
        "Signal"
    ] = -1

    # Detect signal changes
    stock["Trade"] = (
        stock["Signal"].diff()
    )

    return stock