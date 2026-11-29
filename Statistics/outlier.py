import pandas as pd
import matplotlib.pyplot as plt

data = [20000, 22000, 25000, 23000, 24000, 200000]

# Calculate Q1 and Q3
Q1 = pd.Series(data).quantile(0.25)
Q3 = pd.Series(data).quantile(0.75)

# Calculate IQR
IQR = Q3 - Q1

# Calculate lower and upper limits
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Remove outliers using for loop
new_data = []

for x in data:
    if lower <= x <= upper:
        new_data.append(x)

# Print results
print("Original Data:", data)
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower)
print("Upper Limit:", upper)
print("Cleaned Data:", new_data)

# Create Bar Chart
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
#plt.subplot(rows, columns, position)
plt.bar(range(len(data)), data)
plt.title("Before Outlier Treatment")
plt.xlabel("Data Index")
plt.ylabel("Salary")

plt.subplot(1, 2, 2)
plt.bar(range(len(new_data)), new_data)
plt.title("After Outlier Treatment")
plt.xlabel("Data Index")
plt.ylabel("Salary")

plt.tight_layout()
plt.show()