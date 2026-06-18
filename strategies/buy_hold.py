def buy_and_hold(stock):

    # staring portfolio value
    starting_money = 1000
    # get the first avaliable stock price 
    first_price = (
        stock["Close"]
        .iloc[0]
        .item()
    )

    # get the final stock price 
    last_price = (
        stock["Close"]
        .iloc[-1]
        .item()
    )

    # calculate how many shares can be bought initially 
    shares_bought = (
        starting_money
        / first_price
    )

    final_value = (
        shares_bought
        * last_price
    )

    # calculate the overall profit or loss
    profit = (
        final_value
        - starting_money
    )

    return (
        final_value,
        profit
    )