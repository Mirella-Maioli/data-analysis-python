import pandas as pd
import matplotlib.pyplot as plt

# Example dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [1200, 1500, 1700, 1600, 2000]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("\nAverage sales:")
print(df["Sales"].mean())

# Plot chart
plt.plot(df["Month"], df["Sales"])
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
