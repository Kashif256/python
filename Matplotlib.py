# MATPLOTLIB

# Matplotlib is a Python library used for Data Visualization.
# It converts numerical data into charts and graphs.

# Installation:  python -m pip install matplotlib

# Import:
# import matplotlib.pyplot as plt

# Important functions:
# plt.bar()     - Bar chart
# plt.plot()    - Line chart
# plt.pie()     - Pie chart
# plt.hist()    - Histogram
# plt.scatter() - Scatter plot
# plt.show()    - Display the chart

from turtle import pd

import matplotlib.pyplot as plt

import pandas as pd

#plt.bar(["Mobile", "Laptop", "Tablet"], [100, 200, 150])

#plt.title("Product Sales")
#plt.show()

Data = {
    'Years': [2018, 2019, 2020, 2021, 2022],
    'Sales': [100, 200, 150, 300, 250]
}

type(Data)

df = pd.DataFrame(Data)

df = pd.DataFrame(Data, columns=['Years', 'Sales'])

# df.plot(x='Years', y='Sales', kind='pie', autopct='%1.1f%%') # for pie chart

# df.plot(x='Years', y='Sales', kind='bar') # for bar chart 

# df.plot(x='Years', y='Sales', kind='barh') # for horizontal bar chart 

# df.plot(x='Years', y='Sales', kind='hist') # for histogram

#df.plot(x='Years', y='Sales', kind='scatter') # for scatter plot


plt.show()

print(df)

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv(r"c:\Users\kashi\Downloads\duumy_dataset_py.csv")
#df.plot(x='Name', y='Salary_INR', kind='bar') # for bar chart
#df.plot(x='Name', y='Salary_INR', kind='barh') # for horizontal bar chart
#df.plot(x='Name', y='Salary_INR', kind='scatter') # for scatter plot
#df.plot(x='Name', y='Salary_INR', kind='pie', explode=(1, 0, 0, 0, 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)) # for pie chart
#df.plot(x='Name', y='Salary_INR', kind='hist') # for histogram

# print(df['Gender'].value_counts())  # for count the value in the column 
# print(df['Name'].value_counts().plot(kind='bar'))  # for count the value in the column and plot the bar chart of it
# print(df['Name'].value_counts().plot(kind='bar' , color = 'blue'))  # for color the bar chart of itt
# df.plot(x='Age', y='Salary_INR' ,kind='bar', color = ['yellow', 'Red', 'green']) # for bar chart

plt.show()


# box plot
# Minimum	Lowest value (excluding outliers)
# Q1 (25%)	25% of data falls below this
# Median (50%)	Middle value
# Q3 (75%)	75% of data falls below this
# Maximum	Highest value (excluding outliers)
# Outliers	Unusually distant values

df['Salary_INR'].plot(kind='box')

plt.title("Employee Salary Distribution")
plt.ylabel("Salary")
plt.show()