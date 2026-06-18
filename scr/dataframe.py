import yfinance as yf

# cryptocurrency tickers (Yahoo Finance symbols)
tickers = ['BTC-USD', 'ETH-USD']

# yf.download library for BTC and ETH (from Yahoo Finance), for the given tickers and between the specified dates
crypto_data = yf.download(tickers, start='2020-01-01', end='2025-08-31')

# save the data to CSV
crypto_data.to_csv('crypto_data.csv')

print("Data downloaded and saved to crypto_data.csv")