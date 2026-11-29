import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel(r"C:\Users\kashi\Downloads\duumy_dataset_missing_py.xlsx")
# updated_df = df.dropna(axis=0)  # // Drop rows with missing values

# Fill numerical columns with mean and mode
# df['Age'] = df['Age'].fillna(df['Age'].mean())

# Fill text columns with mode
# df['Name'] = df['Name'].fillna(df['Name'].mode()[0])

# df['Salary_INR'] = df['Salary_INR'].fillna(df['Salary_INR'].mean())

# Forward Filling
#updated_df = df.ffill()
# print(updated_df)

# Backward Filling
df.bfill(inplace=True)

print(df)
