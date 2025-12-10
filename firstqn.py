import pandas as pd
df = pd.read_csv('olympics.csv')
rows, cols = df.shape
print("Rows:", rows)
print("Columns:", cols)
