import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing

df =pd.read_csv(r"C:\Users\kashi\Downloads\duumy_dataset_py.csv")
# print(df.head(5))

df1= df.drop(columns=['Name', 'Employee_ID', 'Position'] )
#print(df1.head(5)) # it drops the unnecesary bin which are not required for analysis and which would just capture space

df2 = df. Age.min()
#print(df2) # it is used to find the minimum value of the column Age

labels =  ['0-20', '21-40', '41-60', '61-80', '81-100']  # labels are used to give the name to the bins which we are going to create for the column Age
bins = [0, 20, 40, 60, 80, 100] # we have to define the bins for the column Age which we are going to create for the column Age

df3 = df1['Age_binned'] = pd.cut(df1['Age'], bins=bins, labels=labels, right=False)
#print(df3.head(5))  # it create the record in the form of bins and labels
df4 = df3.value_counts()  # it is used to count the number of records in each bin 

print(df4) # it it gives the count of each bin in the form of series


# making to a bar chart on the data

plt.bar(df4.index, df4.values, color='blue', width=0.5) # in this it is used to create the bar chart for the data which we have created in the form of bins and labels the df4.index is used to get the index of the series and df4.values is used to get the values of the series


# for creating x and y label 
plt.xlabel('Age Bins')
plt.ylabel('Count')
# creating title for the bar chart
plt.title('Distribution of Age')
# for show the output of the bar chart
plt.show()