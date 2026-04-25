# -------------------------------------------------
# EMI MASTER - WEEK 4
# EMI Formula Modularization using Functions
# -------------------------------------------------

# -------------------------------
# Validation Functions
# -------------------------------

def validate_rate(rate):
    if rate <= 0:
        return False
    return True


def validate_tenure(tenure):
    if tenure <= 0:
        return False
    return True


# -------------------------------
# EMI Calculation Functions
# -------------------------------

def compute_emi(principal, rate, tenure_months):
    monthly_rate = rate / (12 * 100)
    n = tenure_months

    emi = (principal * monthly_rate * (1 + monthly_rate) ** n) / \
          ((1 + monthly_rate) ** n - 1)

    return emi


def compute_monthly_interest(principal, rate):
    monthly_rate = rate / (12 * 100)
    return principal * monthly_rate


def compute_monthly_principal(emi, interest):
    return emi - interest


# -------------------------------
# Main Menu System
# -------------------------------

while True:
    print("\n===================================")
    print("       EMI MASTER - WEEK 4        ")
    print("===================================")
    print("1. Compute EMI")
    print("2. Exit")
    print("===================================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        principal = float(input("Enter Loan Amount (₹): "))
        rate = float(input("Enter Annual Interest Rate (%): "))
        tenure_years = int(input("Enter Loan Tenure (Years): "))

        if principal <= 0:
            print("Loan amount must be greater than 0.")
            continue

        if not validate_rate(rate):
            print("Invalid interest rate.")
            continue

        if not validate_tenure(tenure_years):
            print("Invalid tenure.")
            continue

        tenure_months = tenure_years * 12

        # EMI Calculation
        emi = compute_emi(principal, rate, tenure_months)

        # First Month Breakdown
        interest = compute_monthly_interest(principal, rate)
        principal_component = compute_monthly_principal(emi, interest)

        print("\n========== EMI DETAILS ==========")
        print(f"Monthly EMI        : ₹{emi:,.2f}")
        print(f"1st Month Interest : ₹{interest:,.2f}")
        print(f"1st Month Principal: ₹{principal_component:,.2f}")
        print("=================================")

    elif choice == "2":
        print("Exiting EMI MASTER.")
        break

    else:
        print("Invalid choice. Please select 1 or 2.")