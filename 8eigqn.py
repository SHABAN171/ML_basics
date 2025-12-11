import pandas as pd
df = pd.read_csv("olympics.csv", header=4)

print(df[["Edition", "Medal", "Gender", "Sport"]])
