# ---------------------------------------------
# WEEK 8 - CSV File Handling (Proper Version)
# ---------------------------------------------

import csv

def save_loan():
    loan_id = int(input("Enter Loan ID: "))
    amount = float(input("Enter Loan Amount: "))
    rate = float(input("Enter Interest Rate: "))
    tenure = int(input("Enter Tenure (Years): "))

    with open("loans.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([loan_id, amount, rate, tenure])

    print("Loan saved successfully ")


def load_loans():
    try:
        with open("loans.csv", "r") as file:
            reader = csv.reader(file)
            print("\nSaved Loans:")
            for row in reader:
                print(row)
    except:
        print("No file found ")


# Run
save_loan()
load_loans()