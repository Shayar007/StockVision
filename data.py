import yfinance as yf
import pandas as pd

def download_stock_data(ticker="RELIANCE.NS"):
    print("Downloading stock market data...")

    data = yf.download(
        ticker,
        period="5y",
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        raise ValueError("Stock data could not be downloaded.")

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data[["Open", "High", "Low", "Close", "Volume"]]
    data.dropna(inplace=True)

    print("\nData downloaded successfully!")
    print(data.head())
    print("\nDataset shape:", data.shape)

    return data
