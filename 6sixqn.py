import pandas as pd
df = pd.read_csv('olympics.csv')
df.isnull().sum()
print(df.isnull().sum())
