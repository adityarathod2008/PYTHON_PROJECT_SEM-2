# ---------------------------------------------
# WEEK 11 - Exception Handling (Better Version)
# ---------------------------------------------

class LoanError(Exception):
    pass


def get_input():
    try:
        p = float(input("Enter Loan Amount: "))
        r = float(input("Enter Rate: "))
        t = int(input("Enter Tenure: "))

        if p <= 0:
            raise LoanError("Loan must be positive")
        if r <= 0:
            raise LoanError("Rate must be positive")
        if t <= 0:
            raise LoanError("Tenure must be positive")

        return p, r, t

    except ValueError:
        print("Invalid number")
        return None


def main():
    data = get_input()

    if data:
        print("Valid Input ")


main()