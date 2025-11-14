"In this code i want to create a heat map for the correlati0ns between GDP,CPI,MONEy SUPPLY on the USD,GBP and JPY exchange rates"
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#insert data from the csv file
data={
    'USD_ZAR': [0.063, 0.060, -0.079,0.028],
    'GBP_ZAR': [0.093, 0.089, -0.164,0.027],
    'JPY_ZAR': [0.162,0.154,-0.105,-0.114]
}

df=pd.DataFrame(data,index=['CPI','GDP','MONEY SUPPLY','TERMS OF TRADE'])

#Create the heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap between Economic Indicators and Exchange Rates')
plt.xlabel('Exchange Rates')
plt.ylabel('Economic Indicators')
plt.show()