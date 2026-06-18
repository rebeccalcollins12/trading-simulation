
# impoort stock data and trading staratergies 
from stock_data import get_stock_data
from strategies.moving_averages import (
    moving_average_strategy
)
from strategies.momentum import (
    momentum_strategy
)
from strategies.mean_reversion import (
    mean_reversion_strategy
)
from strategies.buy_hold import (
    buy_and_hold
)

from backtest import run_backtest

# download the microsoft stock data 
stock = get_stock_data(
    "MSFT",
    "2020-01-01",
    "2025-01-01"
)

# store the available startergies 
strategies = {
    "Moving Average":
    moving_average_strategy,

    "Momentum":
    momentum_strategy,

    "Mean Reversion":
    mean_reversion_strategy
}


print("\n------ STRATEGY COMPARISON ------")


# run each stratergy in the same dataset 
for name, strategy in strategies.items():

    test_stock = stock.copy()

    # generate trading signals 
    test_stock = strategy(
        test_stock
    )
    # run back test 
    results = run_backtest(
        test_stock
    )

    final_value = results[-1]
    profit = (
        final_value - 1000
    )

    # print the performance results 
    print(
        f"{name}: "
        f"£{final_value:.2f} "
        f"(Profit £{profit:.2f})"
    )


# compare against buy and hold 
buy_hold_value, buy_hold_profit = (
    buy_and_hold(stock)
)

print(
    f"Buy & Hold: "
    f"£{buy_hold_value:.2f} "
    f"(Profit £{buy_hold_profit:.2f})"
)