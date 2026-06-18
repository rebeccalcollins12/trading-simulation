import yfinance as yf # python libary for importing yahoo stock 

def get_stock_data(
    ticker,
    start,
    end
):

    # download historical stock prices between the selected date 
    stock = yf.download(
        ticker,
        start=start,
        end=end
    )

    return stock