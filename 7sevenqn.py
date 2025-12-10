import pandas as pd
df =pd.read_csv('olympics.csv')
df_clean = df.dropna()
print(df_clean)