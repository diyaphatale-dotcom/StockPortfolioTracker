
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 135
}

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

total_investment = 0
portfolio = []

while True:
    stock_name = input("\nEnter Stock Name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        portfolio.append([stock_name, quantity, stock_prices[stock_name], investment])

        print(f"Investment in {stock_name}: ${investment}")

    else:
        print("Stock not found! Please enter a valid stock name.")

print("\n========== PORTFOLIO SUMMARY ==========")

for item in portfolio:
    print(f"Stock: {item[0]}")
    print(f"Quantity: {item[1]}")
    print(f"Price per Share: ${item[2]}")
    print(f"Investment: ${item[3]}")
    print("---------------------------")

print(f"Total Investment Value: ${total_investment}")


choice = input("\nDo you want to save the result in a text file? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=========================\n")

        for item in portfolio:
            file.write(f"Stock: {item[0]}\n")
            file.write(f"Quantity: {item[1]}\n")
            file.write(f"Price per Share: ${item[2]}\n")
            file.write(f"Investment: ${item[3]}\n")
            file.write("-------------------------\n")

        file.write(f"Total Investment Value: ${total_investment}\n")

    print("Portfolio saved successfully in 'portfolio.txt'.")

else:
    print("Result not saved.")

print("\nThank you for using the Stock Portfolio Tracker!")
