def simple_moving_average_strategy(df):
    sma = df['Close'].rolling(window=20).mean()
    current_price = df['Close']

    if current_price.iloc[-1] > sma.iloc[-1]:
        return "BUY"
    elif current_price.iloc[-1] < sma.iloc[-1]:
        return "SELL"
    else:
        return "HOLD"

def bollinger_bands_strategy(df):
    # TODO: Implement Bollinger Bands strategy
    return "HOLD"

def rsi_strategy(df):
    # TODO: Implement RSI strategy
    return "HOLD"

def macd_strategy(df):
    # TODO: Implement MACD strategy
    return "HOLD"

def combined_strategy(df):
    # TODO: Combine above strategies to make a final decision
    return "HOLD"

def print_strategy_recommendations(data):
    """
    Print recommendations from all strategies.
    """
    strategies = {
        "Simple Moving Average": simple_moving_average_strategy,
        "Bollinger Bands": bollinger_bands_strategy,
        "RSI": rsi_strategy,
        "MACD": macd_strategy,
        "Combined Strategy": combined_strategy
    }

    print("\n🤖 Strategy Recommendations:")
    for name, strategy in strategies.items():
        recommendation = strategy(data)
        print(f"{name}: {recommendation}")

