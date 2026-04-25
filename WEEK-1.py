# -------------------------------------------------
# EMI MASTER - WEEK 1
# Basic EMI Input System
# -------------------------------------------------

print("===================================")
print("        EMI MASTER - WEEK 1       ")
print("===================================\n")

# Taking Loan Amount
principal = float(input("Enter Loan Amount (₹): "))

# Taking Annual Interest Rate
rate = float(input("Enter Annual Interest Rate (%): "))

# Taking Loan Tenure in Years
tenure_years = int(input("Enter Loan Tenure (Years): "))

# -----------------------------
# Basic Validation
# -----------------------------

if principal <= 0:
    print("\nError: Loan amount must be greater than 0.")

elif rate <= 0:
    print("\nError: Interest rate must be greater than 0.")

elif tenure_years <= 0:
    print("\nError: Loan tenure must be greater than 0.")

else:
    # Convert years into months
    tenure_months = tenure_years * 12

    # Display Loan Details
    print("\n========== LOAN DETAILS ==========")
    print(f"Loan Amount        : ₹{principal:,.2f}")
    print(f"Interest Rate      : {rate:.2f}% per annum")
    print(f"Loan Tenure        : {tenure_years} Years")
    print(f"Tenure (in months) : {tenure_months} Months")
    print("===================================")

    print("\nInput Capture Successful ✅")0-=l]
