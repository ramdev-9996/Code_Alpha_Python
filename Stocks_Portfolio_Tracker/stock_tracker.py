# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print()

while True:
    stock_name = input("Enter Stock Name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Please choose from the list.\n")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    portfolio[stock_name] = quantity

print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment
    print(f"{stock} - {quantity} shares × ${stock_prices[stock]} = ${investment}")

print(f"\nTotal Investment = ${total_investment}")

# Save report to text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("------------------------\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock} - {quantity} shares = ${investment}\n")

    file.write(f"\nTotal Investment = ${total_investment}")

print("\nPortfolio saved successfully to 'portfolio.txt'")