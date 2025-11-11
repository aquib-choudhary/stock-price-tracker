
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

print(" Simple Stock Price Tracker & Visualizer")


ticker_symbol = input("Enter the stock ticker symbol (e.g., AAPL, TSLA, INFY.NS): ").upper()
period = input("Enter the time period (e.g., 1mo, 3mo, 6mo, 1y, 2y): ")


print(f"\nFetching data for {ticker_symbol}...")
stock_data = yf.download(ticker_symbol, period=period)


if stock_data.empty:
    print("No data found. Please check the symbol or try a different one.")
else:
    print(f"\nShowing data for {ticker_symbol}:\n")
    print(stock_data.tail())

    # Plot closing prices
    plt.figure(figsize=(10, 5))
    plt.plot(stock_data.index, stock_data['Close'], label='Closing Price')
    plt.title(f"{ticker_symbol} Stock Price Over Time")
    plt.xlabel("Date")
    plt.ylabel("Price (in USD)")
    plt.legend()
    plt.grid(True)
    plt.show()