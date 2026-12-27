products = []
prices = []
quantities = []

while True:

    print("\n===== SHOPPING MENU =====")
    print("1. Add Product")
    print("2. View Cart")
    print("3. Generate Bill")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        if price <= 0 or quantity <= 0:
            print("Invalid product details")
            continue

        products.append(name)
        prices.append(price)
        quantities.append(quantity)

        print("Product added successfully!")

    elif choice == 2:

        print("\n===== YOUR CART =====")

        for i in range(len(products)):
            print(products[i],
                  "Price:", prices[i],
                  "Quantity:", quantities[i])

    elif choice == 3:

        total = 0

        print("\n===== FINAL BILL =====")

        for i in range(len(products)):

            amount = prices[i] * quantities[i]

            print(products[i], "=", amount)

            total += amount

        if total >= 5000:
            discount = total * 0.20
        elif total >= 2000:
            discount = total * 0.10
        else:
            discount = 0

        final_amount = total - discount

        print("\nTotal Amount:", total)
        print("Discount:", discount)
        print("Final Amount:", final_amount)

        break

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
