import yfinance as yf
import pandas as pd

def fetch_candle_data(symbol, interval="1m", days=1):
    # Download historical data
    df = yf.download(tickers=symbol, interval=interval, period=f"{days}d", progress=False)

    if df.empty:
        return pd.DataFrame()

    # Reset index to move Datetime from index to column
    df = df.reset_index()

    # Rename volume column to match your expected structure (if needed)
    df.rename(columns={"Volume": "volume"}, inplace=True)

    # Ensure 'Close' column is present with the correct name
    df["Close"] = pd.to_numeric(df["Close"], errors='coerce')

    # Drop rows with missing values just in case
    df.dropna(subset=["Close"], inplace=True)

    return df
