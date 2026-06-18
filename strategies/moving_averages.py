def moving_average_strategy(stock):

    # calculate the short term moving average 
    stock["MA20"] = (
        stock["Close"]
        .rolling(window=20)
        .mean()
    )

    #calculate the long term moving average 
    stock["MA50"] = (
        stock["Close"]
        .rolling(window=50)
        .mean()
    )

    # default signal is neutral 
    stock["Signal"] = 0

    stock.loc[
        stock["MA20"] > stock["MA50"],
        "Signal"
    ] = 1

    stock.loc[
        stock["MA20"] < stock["MA50"],
        "Signal"
    ] = -1

    # generae the buy and sell signal by change in trend direction 
    stock["Trade"] = (
        stock["Signal"]
        .diff()
    )

    return stock