
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import preprocessing

# 1. Load dataset
df = pd.read_csv(r"C:\Users\kashi\Downloads\churn.csv")


# 2. Basic EDA

# print(df.head(5))
# print(df.shape)
# print(df.columns.values)
# print(df.dtypes)
# print(df.describe())

print(df['Churn?'].value_counts())


# 3. Univariate Analysis - Churn Distribution

churn = df['Churn?'].value_counts().plot(kind='bar', figsize=(8, 6))

plt.xlabel('Churn', labelpad=10)
plt.ylabel('Count', labelpad=10)
plt.title('Churn Distribution')
plt.show()


# 4. Dataset Information

df.info(verbose=True)


# 5. Missing Value Analysis

missing = pd.DataFrame(
    (df.isnull().sum() * 100 / df.shape[0])
).reset_index()

plt.figure(figsize=(10, 6))

sns.barplot(x='index', y=0, data=missing)

plt.xticks(rotation=90, fontsize=7)
plt.title("% of Missing Values")
plt.ylabel("%")
plt.show()

print(missing)


# 6. Create a copy of dataset

new_df = df.copy()


# 7. Convert Account Length into numeric

new_df['Account Length'] = pd.to_numeric(
    new_df['Account Length'], errors='coerce'
)


# 8. Check missing values

print(new_df.isnull().sum())


# 9. Missing Value Treatment

# Drop rows containing missing values
# Your current dataset has no missing values,
# so this step is not necessary.

# new_df.dropna(how='any', inplace=True)


# 10. Binning

labels = ['0-20', '21-40', '41-60', '61-80', '81-100']

new_df['Account Length_binned'] = pd.cut(
    new_df['Account Length'],
    bins=[0, 20, 40, 60, 80, 101],
    labels=labels,
    right=False
)

print(new_df['Account Length_binned'].value_counts())


# 11. Univariate Analysis - Categorical Variables

categorical_columns = ["Int'l Plan", "VMail Plan"]

for predictor in categorical_columns:
    plt.figure(figsize=(6, 4))
    sns.countplot(x=predictor, data=new_df)
    plt.title(predictor + " Distribution")
    plt.show()


# 12. Bivariate Analysis - Categorical vs Categorical

categorical_columns = ["Int'l Plan", "VMail Plan"]

for predictor in categorical_columns:
    plt.figure(figsize=(6, 4))
    sns.countplot(x=predictor, hue='Churn?', data=new_df)
    plt.title(predictor + " vs Churn")
    plt.show()


# 13. Bivariate Analysis - Numerical vs Categorical

sns.boxplot(x='Churn?', y='Day Mins', data=new_df)
plt.title("Day Minutes vs Churn")
plt.show()

sns.boxplot(x='Churn?', y='CustServ Calls', data=new_df)
plt.title("Customer Service Calls vs Churn")
plt.show()


# 14. Bivariate Analysis - Numerical vs Numerical

sns.scatterplot(
    x='Day Mins',
    y='Eve Mins',
    hue='Churn?',
    data=new_df
)

plt.title("Day Minutes vs Evening Minutes")
plt.show()


# 15. Correlation Analysis

numerical_df = new_df.select_dtypes(include='number')

correlation = numerical_df.corr()

plt.figure(figsize=(12, 8))

sns.heatmap(correlation, annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")
plt.show()
