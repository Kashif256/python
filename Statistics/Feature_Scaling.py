import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler

print("For understanding the minmaxscaller")
df = pd.read_excel(r"C:\Users\kashi\Downloads\duumy_dataset_missing_py.xlsx")

# print(df.head())
new_df = df[['Age', 'Salary_INR']]
new_df = new_df.fillna(new_df.mean())
print(new_df.info())
# print(new_df)
# print(df.describe())

Scaler = MinMaxScaler() # Instantinating the minmaxscaller () function
scaler_data = Scaler.fit_transform(new_df) # Fit and transform the data
print(scaler_data)


print("For understanding the minmaxscaller")
x_array = np.array([[1], [2], [3], [4], [5]])

Scaler = MinMaxScaler() # Instantinating the minmaxscaller () function
scaler_data = Scaler.fit_transform(x_array) # Fit and transform the data
print(scaler_data)


print("-----------------------------")
print("For understanding the Standardization")
# this is also same method like an mixmaxscaller but in this we use the ScandardScaler() function instead of the MinMaxScaler() function


x_array1 = np.array([[1], [2], [3], [4], [5]])

Scaler = StandardScaler() # Instantinating the standardscaller () function
scaler_data = Scaler.fit_transform(x_array1) # Fit and transform the data
print(scaler_data)
