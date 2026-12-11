import math

while True:
    print("\n========== CALCULATOR MENU ==========")
    print("1. Discount Calculator")
    print("2. Simple Interest Calculator")
    print("3. Compound Interest Calculator")
    print("4. Percentage Calculator")
    print("5. Profit and Loss Calculator")
    print("6. EMI Calculator")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # 1. Discount Calculator
    if choice == "1":
        price = float(input("Enter original price: "))
        discount = float(input("Enter discount percentage: "))

        discount_amount = price * discount / 100
        final_price = price - discount_amount

        print("Discount Amount:", discount_amount)
        print("Final Price:", final_price)

    # 2. Simple Interest Calculator
    elif choice == "2":
        p = float(input("Enter principal amount: "))
        r = float(input("Enter annual interest rate (%): "))
        t = float(input("Enter time in years: "))

        si = (p * r * t) / 100
        total = p + si

        print("Simple Interest:", round(si, 2))
        print("Total Amount:", round(total, 2))

    # 3. Compound Interest Calculator
    elif choice == "3":
        p = float(input("Enter principal amount: "))
        r = float(input("Enter annual interest rate (%): "))
        t = float(input("Enter time in years: "))
        n = int(input("Compounding periods per year: "))

        amount = p * (1 + r / (100 * n)) ** (n * t)
        ci = amount - p

        print("Compound Interest:", round(ci, 2))
        print("Total Amount:", round(amount, 2))

    # 4. Percentage Calculator
    elif choice == "4":
        obtained = float(input("Enter obtained marks: "))
        total = float(input("Enter total marks: "))

        if total > 0:
            percentage = (obtained / total) * 100
            print("Percentage:", round(percentage, 2), "%")
        else:
            print("Total marks must be greater than zero.")

    # 5. Profit and Loss Calculator
    elif choice == "5":
        cp = float(input("Enter cost price: "))
        sp = float(input("Enter selling price: "))

        if sp > cp:
            profit = sp - cp
            profit_percent = (profit / cp) * 100 if cp > 0 else 0
            print("Profit:", round(profit, 2))
            print("Profit Percentage:", round(profit_percent, 2), "%")

        elif cp > sp:
            loss = cp - sp
            loss_percent = (loss / cp) * 100 if cp > 0 else 0
            print("Loss:", round(loss, 2))
            print("Loss Percentage:", round(loss_percent, 2), "%")

        else:
            print("No Profit No Loss")

    # 6. EMI Calculator
    elif choice == "6":
        p = float(input("Enter loan amount: "))
        r = float(input("Enter annual interest rate (%): "))
        years = float(input("Enter loan duration (years): "))

        months = years * 12
        monthly_rate = r / (12 * 100)

        if p <= 0 or months <= 0 or r < 0:
            print("Please enter valid loan details.")

        elif monthly_rate == 0:
            emi = p / months
            print("Monthly EMI:", round(emi, 2))

        else:
            emi = (p * monthly_rate * (1 + monthly_rate) ** months) / (
                (1 + monthly_rate) ** months - 1
            )

            print("Monthly EMI:", round(emi, 2))
            print("Total Payment:", round(emi * months, 2))
            print("Total Interest:", round(emi * months - p, 2))

    # 7. Exit
    elif choice == "7":
        print("Thank you for using Calculator!")
        break

    else:
        print("Invalid choice! Please try again.")
