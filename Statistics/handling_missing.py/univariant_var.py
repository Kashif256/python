
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv(r"C:\Users\kashi\Downloads\duumy_dataset_py.csv")

# 2. Select Salary column
salary = df['Salary_INR']

# 3. Statistical Analysis
print("Salary Univariate Analysis")

print("Mean:", salary.mean())
print("Median:", salary.median())
print("Mode:", salary.mode().tolist())

print("Minimum:", salary.min())
print("Maximum:", salary.max())
print("Range:", salary.max() - salary.min())

print("Standard Deviation:", salary.std())
print("Variance:", salary.var())

print("Q1:", salary.quantile(0.25))
print("Q3:", salary.quantile(0.75))
print("IQR:", salary.quantile(0.75) - salary.quantile(0.25))

print("Skewness:", salary.skew())
print("Kurtosis:", salary.kurtosis())

print("Missing Values:", salary.isnull().sum())

# 4. Histogram
plt.figure(figsize=(7, 4))
sns.histplot(salary.dropna(), kde=True)

plt.title("Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 5. Boxplot
plt.figure(figsize=(7, 3))
sns.boxplot(x=salary)

plt.title("Salary Boxplot")
plt.xlabel("Salary (INR)")
plt.tight_layout()
plt.show()
