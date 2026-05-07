# TASK 2: Stock Portfolio Tracker

# Step 1: Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "AMZN": 3300,
    "MSFT": 300
}

total_investment = 0

print("📊 Stock Portfolio Tracker")

# Step 2: Number of stocks
n = int(input("How many stocks do you want to enter? "))

# Step 3: Input loop
for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))
    
    # Step 4: Check stock
    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment
        
        print(f"✅ {stock_name} = {quantity} × {price} = {investment}")
    else:
        print("❌ Stock not found!")

# Step 5: Final result
print("\n💰 Total Investment Value:", total_investment)

# Step 6: Save to file (optional)
save = input("Do you want to save result? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")
    file.write("Total Investment: " + str(total_investment))
    file.close()
    print("📁 Saved to portfolio.txt")