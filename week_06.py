# =================================================
# EMI MASTER - WEEK 6
# Professional Loan Class (OOP Architecture)
# =================================================

class Loan:
    """
    Loan class represents a financial loan and
    provides EMI computation and summary methods.
    """

    def __init__(self, principal: float, rate: float, tenure_years: int):
        if principal <= 0 or rate <= 0 or tenure_years <= 0:
            raise ValueError("All loan values must be positive.")

        self._principal = principal
        self._rate = rate
        self._tenure_years = tenure_years
        self._tenure_months = tenure_years * 12
        self._emi = self._compute_emi()

    # -------------------------
    # Private EMI Calculation
    # -------------------------
    def _compute_emi(self) -> float:
        monthly_rate = self._rate / (12 * 100)

        emi = (
            self._principal * monthly_rate *
            (1 + monthly_rate) ** self._tenure_months
        ) / (
            (1 + monthly_rate) ** self._tenure_months - 1
        )

        return emi

    # -------------------------
    # Public Methods
    # -------------------------
    def get_emi(self) -> float:
        return self._emi

    def generate_summary(self) -> tuple:
        return (
            self._principal,
            self._rate,
            self._tenure_years,
            self._emi
        )

    def display(self) -> None:
        print("\n============== LOAN DETAILS ==============")
        print(f"Principal : ₹{self._principal:,.2f}")
        print(f"Rate      : {self._rate:.2f}%")
        print(f"Tenure    : {self._tenure_years} Years")
        print(f"EMI       : ₹{self._emi:,.2f}")
        print("===========================================")


# Example Usage
if __name__ == "__main__":
    try:
        principal = float(input("Enter Loan Amount: "))
        rate = float(input("Enter Interest Rate (%): "))
        tenure = int(input("Enter Tenure (Years): "))

        loan = Loan(principal, rate, tenure)
        loan.display()

        print("Summary:", loan.generate_summary())

    except ValueError as error:
        print("Error:", error)