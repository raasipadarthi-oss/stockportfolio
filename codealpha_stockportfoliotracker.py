import csv
import matplotlib.pyplot as plt

def stock_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 2700,
        "AMZN": 3300,
        "MSFT": 320,
        "NFLX": 400
    }

    portfolio = []
    total_value = 0

    print("📊 Available stocks:", ", ".join(stock_prices.keys()))

    # 🔁 Multiple stock input
    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper()

        if stock == "DONE":
            break

        if stock in stock_prices:
            try:
                qty = int(input("Enter quantity: "))
            except ValueError:
                print("❌ Please enter a valid number!")
                continue

            price = stock_prices[stock]
            total = price * qty

            portfolio.append([stock, qty, price, total])
            total_value += total

            print(f"✅ {stock} added successfully!")
        else:
            print("❌ Stock not found!")

    # 📊 Portfolio Summary
    print("\n📊 Portfolio Summary")
    for item in portfolio:
        print(f"Stock: {item[0]}, Qty: {item[1]}, Price: {item[2]}, Total: {item[3]}")

    print("\n💰 Total Portfolio Value:", total_value)

    # 💾 Save to CSV
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Total"])

        for item in portfolio:
            writer.writerow(item)

    print("\n💾 Data saved to portfolio.csv")

    # 📈 Graph (Bar Chart)
    if portfolio:
        stocks = [item[0] for item in portfolio]
        values = [item[3] for item in portfolio]

        plt.bar(stocks, values)
        plt.title("📈 Stock Investment Chart")
        plt.xlabel("Stocks")
        plt.ylabel("Investment Value")
        plt.show()

# Run program
stock_tracker()