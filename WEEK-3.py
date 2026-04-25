# -------------------------------------------------
# EMI MASTER - WEEK 3
# Validation Layer + Multiple Loan Storage
# -------------------------------------------------

loans = []   # List to store multiple loan records


# -------------------------------
# Validation Helper Function
# -------------------------------
def get_positive_float(prompt):
    while True:
        value = input(prompt)

        # Clean input
        value = value.strip().replace(",", "")

        try:
            number = float(value)
            if number <= 0:
                print("Value must be greater than 0.")
            else:
                return number
        except:
            print("Invalid input. Please enter a valid number.")


def get_positive_int(prompt):
    while True:
        value = input(prompt)
        value = value.strip()

        try:
            number = int(value)
            if number <= 0:
                print("Value must be greater than 0.")
            else:
                return number
        except:
            print("Invalid input. Please enter a valid integer.")


# -------------------------------
# Main Menu Loop
# -------------------------------
while True:
    print("\n===================================")
    print("       EMI MASTER - WEEK 3        ")
    print("===================================")
    print("1. Add Loan")
    print("2. View All Loans")
    print("3. Exit")
    print("===================================")

    choice = input("Enter your choice: ").strip()

    # -------------------------------
    # Option 1: Add Loan
    # -------------------------------
    if choice == "1":
        principal = get_positive_float("Enter Loan Amount (₹): ")
        rate = get_positive_float("Enter Annual Interest Rate (%): ")
        tenure_years = get_positive_int("Enter Loan Tenure (Years): ")

        tenure_months = tenure_years * 12

        # EMI Calculation
        monthly_rate = rate / (12 * 100)
        n = tenure_months

        emi = (principal * monthly_rate * (1 + monthly_rate) ** n) / \
              ((1 + monthly_rate) ** n - 1)

        # Store loan record in dictionary
        loan_record = {
            "principal": principal,
            "rate": rate,
            "tenure_years": tenure_years,
            "emi": emi
        }

        loans.append(loan_record)

        print("Loan added successfully ✅")

    # -------------------------------
    # Option 2: View All Loans
    # -------------------------------
    elif choice == "2":
        if not loans:
            print("No loans saved yet.")
        else:
            print("\n========== SAVED LOANS ==========")
            for index, loan in enumerate(loans, start=1):
                print(f"\nLoan #{index}")
                print(f"Amount : ₹{loan['principal']:,.2f}")
                print(f"Rate   : {loan['rate']:.2f}%")
                print(f"Tenure : {loan['tenure_years']} Years")
                print(f"EMI    : ₹{loan['emi']:,.2f}")
            print("=================================")

    # -------------------------------
    # Option 3: Exit
    # -------------------------------
    elif choice == "3":
        print("Exiting EMI MASTER.")
        break

    else:
        print("Invalid choice. Please select 1, 2, or 3.")