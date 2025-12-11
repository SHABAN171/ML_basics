import pandas as pd

# Load the CSV using the correct header row
df = pd.read_csv("olympics.csv", header=4)

# Select the required columns
print(df[["Edition", "Medal", "Gender", "Sport"]])
