# ---------------------------------------------
# WEEK 10 - Package Style Structure
# ---------------------------------------------

# Think this as part of a package

def greet():
    print("Welcome to EMI MASTER PACKAGE")

def compute():
    p = 300000
    r = 8
    t = 3

    months = t * 12
    rate = r / (12 * 100)

    emi = (p * rate * (1 + rate)**months) / ((1 + rate)**months - 1)
    print("EMI:", round(emi, 2))


def main():
    greet()
    compute()


main()