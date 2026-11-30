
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
# 2. SELECT NUMERICAL COLUMNS
# =====================================

numeric_df = df.select_dtypes(include=np.number)

print("\nNumerical Columns:")
print(numeric_df.columns.tolist())


# =====================================
# 3. DESCRIPTIVE STATISTICS
# =====================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

print(numeric_df.describe())


# =====================================
# 4. CORRELATION MATRIX
# =====================================

corr = numeric_df.corr()

print("\n========== CORRELATION MATRIX ==========")

print(corr)


# =====================================
# 5. CORRELATION HEATMAP
# =====================================

plt.figure(figsize=(10, 6))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    fmt='.2f',
    linewidths=0.5
)

plt.title("Multivariate Correlation Heatmap")
plt.tight_layout()
plt.show()


# =====================================
# 6. PAIRPLOT
# =====================================

sns.pairplot(
    numeric_df,
    diag_kind='hist'
)

plt.suptitle("Multivariate Pairplot", y=1.02)
plt.show()


# =====================================
# 7. MULTIPLE VARIABLE SCATTER PLOT
# =====================================

# Check whether these columns exist
required_cols = ['Age', 'Experience', 'Salary_INR']

if all(col in numeric_df.columns for col in required_cols):

    plt.figure(figsize=(9, 5))

    scatter = plt.scatter(
        numeric_df['Age'],
        numeric_df['Salary_INR'],
        c=numeric_df['Experience'],
        cmap='viridis',
        s=80
    )

    plt.colorbar(scatter, label='Experience')
    plt.title("Age vs Salary (Colour represents Experience)")
    plt.xlabel("Age")
    plt.ylabel("Salary (INR)")
    plt.tight_layout()
    plt.show()

else:
    print("\nAge, Experience or Salary_INR column is missing.")


# =====================================
# 8. COMPLETED
# =====================================

print("\nMultivariate Analysis Completed!")
