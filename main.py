import pandas as pd

# Read the CSV file
df = pd.read_csv('report.csv')

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Show column names
print("\nColumns:")
print(df.columns.tolist())