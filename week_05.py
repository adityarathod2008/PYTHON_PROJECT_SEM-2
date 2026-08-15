# =================================================
# EMI MASTER - WEEK 5
# Structured Loan Record System (Professional)
# =================================================

from typing import List, Dict, Set


# ------------------------------
# EMI Calculation Function
# ------------------------------
def compute_emi(principal: float, rate: float, tenure_years: int) -> float:
    tenure_months = tenure_years * 12
    monthly_rate = rate / (12 * 100)

    emi = (
        principal * monthly_rate * (1 + monthly_rate) ** tenure_months
    ) / (
        (1 + monthly_rate) ** tenure_months - 1
    )

    return emi


# ------------------------------
# Display Loans as Table
# ------------------------------
def display_loans(loans: List[Dict]) -> None:
    if not loans:
        print("\nNo loan records available.")
        return

    print("\n================ LOAN RECORDS ================")
    print(f"{'No':<4}{'Amount':<15}{'Rate':<10}{'Tenure(M)':<12}{'EMI':<15}")
    print("-" * 60)

    total_emi = 0

    for index, loan in enumerate(loans, start=1):
        print(
            f"{index:<4}"
            f"₹{loan['amount']:<14,.2f}"
            f"{loan['rate']:<10.2f}"
            f"{loan['tenure_months']:<12}"
            f"₹{loan['emi']:<14,.2f}"
        )
        total_emi += loan["emi"]

    summary = (len(loans), total_emi)

    print("-" * 60)
    print(f"Summary (Total Loans, Total EMI): {summary}")
    print("================================================")


# ------------------------------
# Main Program
# ------------------------------
def main():

    loans: List[Dict] = []
    unique_rates: Set[float] = set()

    while True:
        print("\n=========== EMI MASTER - WEEK 5 ===========")
        print("1. Add Loan")
        print("2. View All Loans")
        print("3. View Unique Interest Rates")
        print("4. Exit")

        choice = input("Select option: ").strip()

        if choice == "1":
            try:
                principal = float(input("Enter Loan Amount: "))
                rate = float(input("Enter Interest Rate (%): "))
                tenure_years = int(input("Enter Tenure (Years): "))

                if principal <= 0 or rate <= 0 or tenure_years <= 0:
                    raise ValueError("Values must be positive.")

                emi = compute_emi(principal, rate, tenure_years)

                loan_record = {
                    "amount": principal,
                    "rate": rate,
                    "tenure_months": tenure_years * 12,
                    "emi": emi
                }

                loans.append(loan_record)
                unique_rates.add(rate)

                print("Loan successfully added.")

            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            display_loans(loans)

        elif choice == "3":
            print("Unique Interest Rates:", unique_rates)

        elif choice == "4":
            print("Exiting system.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()