
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================
# 1. LOAD DATASET
# =====================================

df = pd.read_csv(r"C:\Users\kashi\Downloads\duumy_dataset_py.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# =====================================
# 2. SELECT TWO NUMERICAL VARIABLES
# =====================================

x = df['Age']
y = df['Salary_INR']

print("\nBivariate Analysis: Age vs Salary")


# =====================================
# 3. STATISTICAL ANALYSIS
# =====================================

print("\nCorrelation:", x.corr(y))

print("Covariance:", x.cov(y))

print("Age Mean:", x.mean())
print("Salary Mean:", y.mean())

print("Age Median:", x.median())
print("Salary Median:", y.median())


# =====================================
# 4. SCATTER PLOT
# =====================================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    x=x,
    y=y,
    color='blue',
    s=80
)

plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary (INR)")
plt.grid(True)
plt.tight_layout()
plt.show()


# =====================================
# 5. REGRESSION PLOT
# =====================================

plt.figure(figsize=(8, 5))

sns.regplot(
    x=x,
    y=y,
    color='green',
    scatter_kws={'s': 60}
)

plt.title("Age vs Salary Regression")
plt.xlabel("Age")
plt.ylabel("Salary (INR)")
plt.tight_layout()
plt.show()


# =====================================
# 6. CORRELATION HEATMAP
# =====================================

numeric_df = df.select_dtypes(include=np.number)

corr = numeric_df.corr()

plt.figure(figsize=(8, 5))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()


# =====================================
# 7. BOX PLOT
# =====================================

# Create age groups for comparison
df['Age_Group'] = pd.cut(
    df['Age'],
    bins=5
)

plt.figure(figsize=(9, 5))

sns.boxplot(
    x='Age_Group',
    y='Salary_INR',
    data=df,
    palette='Set2'
)

plt.title("Salary Distribution Across Age Groups")
plt.xlabel("Age Group")
plt.ylabel("Salary (INR)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# =====================================
# 8. COMPLETED
# =====================================

print("\nBivariate Analysis Completed!")
