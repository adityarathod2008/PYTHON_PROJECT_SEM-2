# ---------------------------------------------
# WEEK 7 - OOP (Inheritance + Prepayment)
# ---------------------------------------------

# Base Class
class Record:
    def __init__(self, record_id):
        self._record_id = record_id

    def get_record_id(self):
        return self._record_id


# Child Class
class Loan(Record):
    def __init__(self, record_id, principal, rate, tenure):
        super().__init__(record_id)

        self._principal = principal
        self._rate = rate
        self._tenure = tenure
        self._months = tenure * 12
        self._emi = self.compute_emi()
        self._outstanding = principal

    def compute_emi(self):
        r = self._rate / (12 * 100)
        n = self._months
        return (self._principal * r * (1+r)**n) / ((1+r)**n - 1)

    def update_outstanding(self, amount):
        self._outstanding -= amount

    def get_outstanding(self):
        return self._outstanding

    def display(self):
        print("\nLoan ID:", self.get_record_id())
        print("EMI:", round(self._emi,2))
        print("Outstanding:", round(self._outstanding,2))


# Prepayment Class
class Prepayment:
    def __init__(self, amount):
        self.amount = amount

    def apply(self, loan):
        if self.amount > loan.get_outstanding():
            print("Error: Too much prepayment")
        else:
            loan.update_outstanding(self.amount)
            print("Prepayment applied:", self.amount)


# Run
loan = Loan(1, 500000, 8.5, 5)
loan.display()

p = Prepayment(50000)
p.apply(loan)

loan.display()