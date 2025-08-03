# python
class Wallet:
    def __init__(self, cash=10000):
        self.cash = cash
        self.stocks = []
        self.total_profit = 0

    def buy(self, price):
        if self.cash >= price:
            self.stocks.append(price)
            self.cash -= price
            print(f"✅ Bought 1 stock at ₹{price:.2f}")
        else:
            print("❌ Not enough cash to buy.")
    
    def sell(self, price):
        if self.stocks:
            buy_price = self.stocks.pop(0)
            self.cash += price
            profit = price - buy_price
            self.total_profit += profit  # ✅ Track total profit
            print(f"✅ Sold 1 stock at ₹{price:.2f} | Profit: ₹{profit:.2f}")
        else:
            print("❌ No stock to sell.")

    def status(self, current_price):
        print(f"\n💼 Wallet Status:\nCash: ₹{self.cash:.2f} | Stocks Held: {len(self.stocks)}")
        print(f"Total Value: ₹{self.total_value(current_price):.2f}")
        print(f"💰 Total Realized Profit: ₹{self.total_profit:.2f}")  # ✅ Show profit


    def total_value(self, current_price):
        return self.cash + (len(self.stocks) * current_price)

# Example usage to access status and total_value
if __name__ == "__main__":
    wallet = Wallet()
    wallet.buy(500)
    wallet.sell(550)
    wallet.status(600)
    print("Total value (manual call):", wallet.total_value(600))
    print("Total realized profit (manual call):", wallet.total_profit)
    
