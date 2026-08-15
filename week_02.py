# -------------------------------------------------
# EMI MASTER - WEEK 2
# Menu Driven System
# -------------------------------------------------

principal = 0
rate = 0
tenure_years = 0
tenure_months = 0

while True:
    print("\n===================================")
    print("          EMI MASTER MENU         ")
    print("===================================")
    print("1. Enter Loan Details")
    print("2. View Loan Details")
    print("3. Compute EMI")
    print("4. Exit")
    print("===================================")

    choice = input("Enter your choice (1-4): ")

    # -------------------------------
    # Option 1: Enter Loan Details
    # -------------------------------
    if choice == "1":
        principal = float(input("Enter Loan Amount (₹): "))
        rate = float(input("Enter Annual Interest Rate (%): "))
        tenure_years = int(input("Enter Loan Tenure (Years): "))

        if principal <= 0 or rate <= 0 or tenure_years <= 0:
            print("Error: All values must be greater than 0.")
            continue

        tenure_months = tenure_years * 12
        print("Loan details saved successfully ✅")

    # -------------------------------
    # Option 2: View Loan Details
    # -------------------------------
    elif choice == "2":
        if principal == 0:
            print("No loan details entered yet.")
        else:
            print("\n------ LOAN DETAILS ------")
            print(f"Loan Amount        : ₹{principal:,.2f}")
            print(f"Interest Rate      : {rate:.2f}% per annum")
            print(f"Loan Tenure        : {tenure_years} Years")
            print(f"Tenure (in months) : {tenure_months} Months")
            print("--------------------------")

    # -------------------------------
    # Option 3: Compute EMI
    # -------------------------------
    elif choice == "3":
        if principal == 0:
            print("Please enter loan details first.")
        else:
            monthly_rate = rate / (12 * 100)
            n = tenure_months

            emi = (principal * monthly_rate * (1 + monthly_rate) ** n) / \
                  ((1 + monthly_rate) ** n - 1)

            print(f"\nYour Monthly EMI is: ₹{emi:,.2f}")

    # -------------------------------
    # Option 4: Exit
    # -------------------------------
    elif choice == "4":
        print("Exiting EMI MASTER. Thank you!")
        break

    # -------------------------------
    # Invalid Choice
    # -------------------------------
    else:
        print("Invalid choice. Please select between 1 and 4.")