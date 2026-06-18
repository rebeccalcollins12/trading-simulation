def run_backtest(stock):


    # start with the £1000 capital 
    starting_money = 1000
    money = starting_money
    shares = 0

    # store portfolio value after each day
    portfolio_values = []

    # loop though each trading day 
    for i in range(len(stock)):

        signal = stock["Trade"].iloc[i]
        price = stock["Close"].iloc[i].item()

        # buy when buy signal appears 
        if signal == 2 and money > 0:
            shares = money / price
            money = 0

        # sell when sell signal appears 
        elif signal == -2 and shares > 0:
            money = shares * price
            shares = 0

        # current total value of portfolio 
        current_value = (
            money +
            (shares * price)
        )

        portfolio_values.append(
            current_value
        )
    # calculate the final profit 
    final_value = portfolio_values[-1]
    profit = final_value - starting_money


    # display results in the terminal 
    print("\n------ RESULTS ------")
    print(f"Starting Money: £{starting_money}")
    print(f"Final Value: £{final_value:.2f}")
    print(f"Profit/Loss: £{profit:.2f}")

    return portfolio_values