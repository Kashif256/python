import pandas as pd
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv(r"C:\Users\kashi\Downloads\duumy_dataset_py.csv")

# Remove unnecessary columns
df = df.drop(columns=[
    'Unnamed: 7'
], errors='ignore')

# Handle missing values
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])

df['Position'] = df['Position'].fillna(df['Position'].mode()[0])

# 1. Label Encoding for Gender
le = LabelEncoder()
df['Gender'] = le.fit_transform(df['Gender'])

# 2. Dummy Encoding for Position
df = pd.get_dummies(df, columns=['Position'], dtype=int)

print(df.head(10))