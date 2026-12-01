stocks = {
    "TCS": 3500,
    "INFY": 1500,
    "RELIANCE": 2900,
    "HDFCBANK": 1700
}

portfolio = {}

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        stock = input("Enter stock name: ").upper()

        if stock in stocks:
            try:
                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Enter a positive quantity.")
                else:
                    portfolio[stock] = portfolio.get(stock, 0) + quantity
                    print("Stock added successfully!")

            except ValueError:
                print("Please enter a valid number.")

        else:
            print("Stock not available!")

    elif choice == "2":
        total = 0

        print("\nYour Portfolio:")

        for stock, quantity in portfolio.items():
            value = stocks[stock] * quantity
            total += value

            print(stock, "Quantity:", quantity,
                  "Value: Rs.", value)

        print("Total Investment: Rs.", total)

    elif choice == "3":
        print("Thank you for using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid choice!")