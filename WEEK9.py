# ---------------------------------------------
# WEEK 9 - Modules (Practical Example)
# ---------------------------------------------

# Separate function (like module logic)
def compute_emi(p, r, t):
    months = t * 12
    rate = r / (12 * 100)

    emi = (p * rate * (1 + rate)**months) / ((1 + rate)**months - 1)
    return emi


def main():
    p = float(input("Enter Loan Amount: "))
    r = float(input("Enter Rate: "))
    t = int(input("Enter Years: "))

    emi = compute_emi(p, r, t)
    print("Monthly EMI:", round(emi, 2))


main()