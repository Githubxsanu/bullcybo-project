import time
import csv
from datetime import datetime
from strategy import print_strategy_recommendations, combined_strategy
from wallet import Wallet
from data_fetcher import fetch_candle_data

# --- Setup ---
symbol = "RELIANCE.NS"  # Yahoo ticker (for NSE stocks, add ".NS")
wallet = Wallet()

def log_trade(symbol, action, price):
    with open("trades.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), symbol, action, price])

print("\n🔁 BullCybo is now running every 60 seconds...\n")

while True:
    data = fetch_candle_data(symbol)

    if data.empty:
        print("⚠️ No candle data available. Skipping.")
        time.sleep(60)
        continue

    current_price = data["Close"].iloc[-1]
    print(f"\n📈 Current Price of {symbol}: ₹{float(current_price):.2f}")

    print_strategy_recommendations(data)
    decision = combined_strategy(data)

    print(f"\n🚦 BullCybo Suggests: {decision}")
    log_trade(symbol, decision, current_price)

    if decision == "BUY":
        wallet.buy(current_price)
    elif decision == "SELL":
        wallet.sell(current_price)
    else:
        print("🤖 Holding position...")

    wallet.status(float(current_price))
    print("\n⏳ Waiting 60 seconds...\n" + "-" * 40)
    time.sleep(60)
