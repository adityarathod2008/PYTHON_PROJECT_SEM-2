# =========================================================
# EMI MASTER – FINAL COMBINED PROJECT (WEEK 1–12)
# =========================================================

import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# WEEK 11 – EXCEPTION HANDLING
# =========================================================
class LoanError(Exception):
    pass

def validate(p, r, t):
    if p <= 0:
        raise LoanError("Principal must be positive")
    if r <= 0:
        raise LoanError("Rate must be positive")
    if t <= 0:
        raise LoanError("Tenure must be positive")

# =========================================================
# WEEK 4 – FUNCTIONS
# =========================================================
def compute_emi(p, r, t):
    months = t * 12
    rate = r / (12 * 100)
    return (p * rate * (1 + rate)**months) / ((1 + rate)**months - 1)

# =========================================================
# WEEK 6–7 – OOP (Record + Loan + Prepayment)
# =========================================================
class Record:
    def __init__(self, record_id):
        self._id = record_id

    def get_id(self):
        return self._id


class Loan(Record):
    def __init__(self, record_id, p, r, t):
        super().__init__(record_id)
        self.p = p
        self.r = r
        self.t = t
        self.months = t * 12
        self.emi = compute_emi(p, r, t)
        self.outstanding = p

    def update_outstanding(self, amount):
        self.outstanding -= amount

    def display(self):
        print("\nLoan ID:", self.get_id())
        print("EMI:", round(self.emi, 2))
        print("Outstanding:", round(self.outstanding, 2))


class Prepayment:
    def __init__(self, amount):
        self.amount = amount

    def apply(self, loan):
        if self.amount > loan.outstanding:
            print("❌ Too much prepayment")
        else:
            loan.update_outstanding(self.amount)
            print("✅ Prepayment applied:", self.amount)

# =========================================================
# WEEK 8 – CSV
# =========================================================
def save_csv(loan):
    with open("loans.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([loan.get_id(), loan.emi, loan.outstanding])

def load_csv():
    try:
        with open("loans.csv", "r") as f:
            for row in csv.reader(f):
                print(row)
    except:
        print("No file found")

# =========================================================
# WEEK 12 – ANALYTICS
# =========================================================
def analyze(loan):
    r = loan.r / (12 * 100)
    balance = []
    rem = loan.p

    for i in range(loan.months):
        interest = rem * r
        principal = loan.emi - interest
        rem -= principal
        balance.append(rem)

    arr = np.array(balance)

    df = pd.DataFrame({
        "Month": range(1, loan.months+1),
        "Balance": arr
    })

    print("\nData Preview:")
    print(df.head())

    plt.plot(df["Month"], df["Balance"])
    plt.title("Loan Balance Trend")
    plt.xlabel("Month")
    plt.ylabel("Balance")
    plt.show()

# =========================================================
# WEEK 2–3–5 – MENU + LIST + DICT
# =========================================================
loans = []

while True:
    print("\n===== EMI MASTER =====")
    print("1. Add Loan")
    print("2. View Loans")
    print("3. Prepayment")
    print("4. Save & Load CSV")
    print("5. Analyze")
    print("6. Exit")

    choice = input("Enter choice: ")

    # ADD LOAN
    if choice == "1":
        try:
            p = float(input("Amount: "))
            r = float(input("Rate: "))
            t = int(input("Years: "))

            validate(p, r, t)

            loan = Loan(len(loans)+1, p, r, t)
            loans.append(loan)

            print("Loan added ✅")

        except Exception as e:
            print("Error:", e)

    # VIEW LOANS
    elif choice == "2":
        for loan in loans:
            loan.display()

    # PREPAYMENT
    elif choice == "3":
        if loans:
            idx = int(input("Select Loan ID: ")) - 1
            amt = float(input("Enter Prepayment: "))

            p = Prepayment(amt)
            p.apply(loans[idx])
        else:
            print("No loans available")

    # CSV
    elif choice == "4":
        for loan in loans:
            save_csv(loan)
        load_csv()

    # ANALYSIS
    elif choice == "5":
        if loans:
            analyze(loans[0])
        else:
            print("No loans")

    # EXIT
    elif choice == "6":
        break

    else:
        print("Invalid choice")