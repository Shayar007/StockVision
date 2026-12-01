import pandas as pd

def create_features(data):
    df = data.copy()

    # Daily percentage return
    df["Return"] = df["Close"].pct_change()

    # Moving averages
    df["MA5"] = df["Close"] / df["Close"].rolling(5).mean() - 1
    df["MA10"] = df["Close"] / df["Close"].rolling(10).mean() - 1

    # Market volatility
    df["Volatility"] = df["Return"].rolling(5).std()

    # Daily price range
    df["High_Low"] = (df["High"] - df["Low"]) / df["Close"]

    # Opening and closing price difference
    df["Open_Close"] = (df["Close"] - df["Open"]) / df["Open"]

    # Volume change
    df["Volume_Change"] = df["Volume"].pct_change()

    columns = [
        "Return", "MA5", "MA10", "Volatility",
        "High_Low", "Open_Close", "Volume_Change"
    ]

    X = df[columns].replace([float("inf"), -float("inf")], pd.NA)
    X = X.dropna()

    # 1 = next trading day UP, 0 = DOWN or unchanged
    y = (df["Close"].shift(-1) > df["Close"]).astype(float)
    y[df["Close"].shift(-1).isna()] = float("nan")
    y = y.loc[X.index]

    return X, y
