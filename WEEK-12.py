# ---------------------------------------------
# WEEK 12 - Analysis (NumPy + Pandas + Matplotlib)
# ---------------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Loan data
principal = 500000
rate = 8.5
tenure = 5

months = tenure * 12
r = rate / (12 * 100)

# EMI
emi = (principal * r * (1 + r)**months) / ((1 + r)**months - 1)

balance = []
remaining = principal

# Generate balance + interest
for i in range(months):
    interest = remaining * r
    principal_paid = emi - interest
    remaining -= principal_paid

    balance.append(remaining)

# NumPy array
arr = np.array(balance)

# Pandas DataFrame
df = pd.DataFrame({
    "Month": range(1, months+1),
    "Balance": arr
})

print(df.head())

# Graph
plt.plot(df["Month"], df["Balance"])
plt.xlabel("Month")
plt.ylabel("Outstanding Balance")
plt.title("Loan Balance Trend")
plt.show()