stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 420,
    "AMZN": 170
}

total_investment = 0

print("Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))

num_stocks = int(input("How many different stocks do you own :  "))

portfolio = {}

for i in range(num_stocks):
    stock = input("\nEnter stock symbol: ").upper()

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock} : "))
        portfolio[stock] = quantity

        investment = stock_prices[stock] * quantity
        total_investment += investment
    else:
        print("Stock not found!")

print("\n     Portfolio Summary     ")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value = ${total_investment}")

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("Portfolio saved to portfolio.txt")