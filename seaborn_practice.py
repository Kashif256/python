# SEABORN IN PYTHON

# Seaborn is a Python data visualization library.
# It is used to create attractive and informative statistical graphs.
# It is built on top of Matplotlib.
# It works well with Pandas DataFrames.
# It helps identify patterns, trends, relationships and distributions.

print("KDE Plot - Kernel Density Estimation Plot")

#import seaborn as sns
#import matplotlib.pyplot as plt
#import pandas as pd

#df = pd.read_csv(r"C:\Users\kashi\Downloads\Iris.csv")

#print(df.columns)

#sns.kdeplot(df['SepalLengthCm'], fill=True, color='r')
#sns.distplot(df['SepalLengthCm'], color='r')  # it is an combination of kde plot

#plt.title("KDE Plot for Sepal Length")
#plt.xlabel("Sepal Length")
#plt.ylabel("Density")
#plt.show()

# import seaborn as sns
#import matplotlib.pyplot as plt
#import pandas as pd

#df = pd.read_csv(r"C:\Users\kashi\Downloads\Iris.csv")

#sns.pairplot(df, hue='Species')

#plt.show()

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

Data = {
    'Years': [2018, 2021, 2022],
    'Sales': [100,  300, 250]
}

df = pd.DataFrame(Data)

# Select first 3 rows
df_1 = df.head(3)

# Create line plot
plt.plot(df_1['Years'], df_1['Sales'], marker='o')

plt.title("Sales Over Years")
plt.xlabel("Years")
plt.ylabel("Sales")

plt.show()